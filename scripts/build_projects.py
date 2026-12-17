"""Build original, self-contained and executable educational research projects."""
from pathlib import Path
import copy,csv,hashlib,io,json,math,sys,zipfile
import numpy as np
from qstudio_quantum.algorithms import LIBRARY,H2_TERMS
from qstudio_quantum.qsir import Circuit,Condition,Register,eval_param,validate
from qstudio_quantum.generators import generate
from qstudio_quantum.parsers import parse_source
from qstudio_quantum.simulator import RunOptions,run,final_statevector,expectation_pauli_sum

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'release-assets';OUT.mkdir(exist_ok=True)
PROJECTS=[]
def measure(c):
 c.num_clbits=max(c.num_clbits,c.num_qubits)
 for q in range(c.num_qubits):c.add('measure',[q],clbits=[q])
 return c
def clean(c):
 c=copy.deepcopy(c);c.operations=[op for op in c.operations if op.gate!='measure'];return c
def make(n,name):return Circuit(n,n,name=name)
def add(slug,title,category,description,circuits,notes,files=None):
 PROJECTS.append(dict(id=slug,title=title,category=category,description=description,circuits=circuits,notes=notes,files=files or {}))
def lib(aid,params=None):return LIBRARY[aid].build(params or {})

bell=lib('bell');xx=clean(bell);xx.add('h',[0]);xx.add('h',[1]);measure(xx)
yy=clean(bell)
for q in [0,1]:yy.add('sdg',[q]);yy.add('h',[q])
measure(yy)
add('bell-coherence','Bell coherence witness','Foundations','Compare three measurement bases to distinguish coherence from a classical mixture.',{'main':bell,'xx_basis':xx,'yy_basis':yy},'For the ideal Phi+ state expect ZZ=+1, XX=+1 and YY=-1. Z-basis counts alone do not establish entanglement. Run each file independently and compare the bases.')
ghz=lib('ghz',{'n':5});ghzx=clean(ghz)
for q in range(5):ghzx.add('h',[q])
measure(ghzx)
add('ghz-parity','Five-qubit GHZ parity','Foundations','Prepare a five-qubit GHZ state and inspect X-basis parity.',{'main':ghz,'x_basis':ghzx},'Z outcomes are 00000 and 11111. X-basis outcomes have even parity. This is an ideal simulator experiment, not a hardware entanglement certificate.')
add('quantum-teleportation','Teleport an arbitrary qubit','Communication','Recover a rotated input using measurement and classical feed-forward.',{'main':lib('teleportation',{'theta':.9,'phi':.4})},'The final inverse preparation checks Bob’s recovered qubit. This dynamic circuit has per-shot trajectories, so a single final statevector is not reported.')
add('superdense-messages','Superdense coding lab','Communication','Encode and recover all four two-bit messages using a shared Bell pair.',{('main' if b=='00' else 'message_'+b):lib('superdense',{'message':b}) for b in ['00','01','10','11']},'Each source file encodes one message. Compare the decoded bitstrings with the selected message; bit 0 is rightmost.')
add('deutsch-jozsa-oracles','Deutsch–Jozsa oracle tests','Algorithms','Compare constant and balanced three-input oracles.',{'main':lib('deutsch_jozsa',{'n':3,'oracle':'balanced','mask':'110'}),'constant':lib('deutsch_jozsa',{'n':3,'oracle':'constant_one','mask':'110'})},'The promise that the oracle is constant or balanced is required. This does not classify arbitrary Boolean functions.')
add('bernstein-vazirani','Recover a hidden bitstring','Algorithms','Query a five-bit parity oracle through Bernstein–Vazirani.',{'main':lib('bernstein_vazirani',{'secret':'10110'})},'The secret is encoded in the oracle and recovered by the quantum circuit. This demonstrates query structure; it is not a cryptanalytic claim.')
add('simon-hidden-period','Simon hidden-period sampling','Algorithms','Sample constraints on a three-bit hidden XOR period.',{'main':lib('simon',{'secret':'101'})},'Measured rows constrain the hidden period through binary linear equations. Interpret the classical post-processing in the Algorithms library for the full recovery workflow.')
add('grover-four-qubit','Grover search over sixteen states','Algorithms','Amplify the marked state 1011 in a four-qubit search space.',{'main':lib('grover',{'marked':'1011','iterations':0})},'The oracle is explicitly constructed for the marked state. The library chooses an appropriate iteration count; this is a small unstructured-search demonstration.')
add('qft-round-trip','Quantum Fourier transform lab','Algorithms','Inspect Fourier encoding and verify the inverse transform.',{'main':lib('qft',{'n':4,'input':11,'verify_inverse':True}),'fourier_only':lib('qft',{'n':4,'input':11,'verify_inverse':False})},'The round trip returns the basis input 1011. Fourier-only measurement is not a direct readout of relative phase; inspect the ideal statevector.')
add('phase-estimation','Estimate an eigenphase','Algorithms','Resolve the exactly representable phase 3/8 with four counting qubits.',{'main':lib('qpe',{'counting_qubits':4,'phase':.375})},'Read the algorithm’s documented output bit order. Exact representability removes truncation error here; arbitrary phases have a finite-resolution distribution.')
add('shor-fifteen','Compiled order finding: N = 15','Algorithms','Inspect the compiled quantum order-finding circuit used to factor fifteen.',{'main':lib('shor15',{'a':7})},'This is the existing hand-compiled N=15 demonstration. It is not general factoring and cannot be scaled to break cryptography by increasing a parameter.')

chsh={}
for i,a in enumerate([0,math.pi/2]):
 for j,b in enumerate([math.pi/4,-math.pi/4]):
  c=clean(bell);c.add('ry',[0],params=[-a]);c.add('ry',[1],params=[-b]);measure(c);chsh['main' if i==j==0 else f'basis_{i}{j}']=c
add('chsh-correlations','CHSH correlation experiment','Foundations','Run four measurement settings and reconstruct the ideal CHSH value.',chsh,'For A0=Z, A1=X, B0=(Z+X)/sqrt(2), B1=(Z-X)/sqrt(2), S=E00+E01+E10-E11 has magnitude 2sqrt(2) ideally. Sampling introduces uncertainty. Four independent ideal simulations are not a loophole-free Bell test.')
ramsey={};rabi={};echo={}
for i,phi in enumerate(np.linspace(0,2*math.pi,9)):
 c=make(1,'Ramsey');c.add('h',[0]);c.add('rz',[0],params=[float(phi)]);c.add('h',[0]);measure(c);ramsey['main' if i==0 else f'phase_{i:02}']=c
 c=make(1,'Rabi');c.add('ry',[0],params=[float(phi)]);measure(c);rabi['main' if i==0 else f'angle_{i:02}']=c
 c=make(1,'spin_echo');c.add('h',[0]);c.add('rz',[0],params=[float(phi)]);c.add('x',[0]);c.add('rz',[0],params=[float(phi)]);c.add('h',[0]);measure(c);echo['main' if i==0 else f'phase_{i:02}']=c
add('ramsey-interference','Ramsey interference scan','Physics','Observe how an accumulated phase becomes a measurable population.',ramsey,'Ideal P(0)=(1+cos(phi))/2. The samples are phase settings, not a continuous animation or a measured coherence time.')
add('rabi-oscillations','Rabi rotation scan','Physics','Explore population oscillations under a controlled single-qubit rotation.',rabi,'Ideal P(1)=sin(theta/2)^2. Angles represent dimensionless integrated drive; no real device calibration is implied.')
add('spin-echo','Quasi-static spin echo','Physics','Cancel a repeated static Z rotation with an intervening X pulse.',echo,'Rz(phi) X Rz(phi)=X, so the ideal readout returns zero. This does not model stochastic decoherence or imperfect pulse hardware.')
c=make(2,'phase_kickback');c.add('x',[1]);c.add('h',[1]);c.add('h',[0]);c.add('cx',[0,1]);c.add('h',[0]);measure(c)
add('phase-kickback','Phase kickback','Foundations','Transfer an eigenvalue phase from a target to an interference measurement.',{'main':c},'The target is prepared in |->. Controlled X applies a minus sign to the control-one branch; the final control reads one.')
c=make(4,'entanglement_swapping')
for a,b in [(0,1),(2,3)]:c.add('h',[a]);c.add('cx',[a,b])
c.add('cx',[1,2]);c.add('h',[1]);c.add('measure',[1],clbits=[1]);c.add('measure',[2],clbits=[2]);c.add('x',[3],condition=Condition([2],1));c.add('z',[3],condition=Condition([1],1));c.add('measure',[0],clbits=[0]);c.add('measure',[3],clbits=[3])
add('entanglement-swapping','Entanglement swapping','Communication','Use a Bell measurement and feed-forward to correlate remote end qubits.',{'main':c},'Compare the outer bits q0 and q3 after corrections. Inner measurement outcomes remain in the four-bit register. This is a dynamic ideal simulation.')
for phase in [False,True]:
 variants={}
 for err in range(3):
  c=make(5,'repetition_code');c.registers=[Register('q','qubit',0,5),Register('output','clbit',0,3),Register('syndrome','clbit',3,2)];c.add('ry',[0],params=[.8]);c.add('cx',[0,1]);c.add('cx',[0,2])
  if phase:
   for q in range(3):c.add('h',[q])
  c.add('z' if phase else 'x',[err])
  if phase:
   for q in range(3):c.add('h',[q])
  for a,b in [(0,3),(1,3),(1,4),(2,4)]:c.add('cx',[a,b])
  c.add('measure',[3],clbits=[3]);c.add('measure',[4],clbits=[4])
  for q,value in [(0,1),(1,3),(2,2)]:c.add('x',[q],condition=Condition([3,4],value))
  c.add('cx',[0,2]);c.add('cx',[0,1]);c.add('ry',[0],params=[-.8]);c.add('measure',[0],clbits=[0]);variants['main' if err==0 else f'error_q{err}']=c
 add('phase-flip-code' if phase else 'bit-flip-code','Phase-flip repetition code' if phase else 'Bit-flip repetition code','Error correction','Extract a syndrome and correct each possible single-wire error.',variants,'The decoded and unprepared logical qubit should read zero. Ancillas carry syndrome bits. This code corrects the specified single-error family, not arbitrary errors, and is not fault-tolerant hardware.')
c=make(3,'cluster_wire');theta=.8;phi=.3;c.add('ry',[0],params=[theta]);c.add('rz',[0],params=[phi]);c.add('h',[1]);c.add('h',[2]);c.add('cz',[0,1]);c.add('cz',[1,2]);c.add('h',[0]);c.add('measure',[0],clbits=[0]);c.add('h',[1]);c.add('measure',[1],clbits=[1]);c.add('x',[2],condition=Condition([1],1));c.add('z',[2],condition=Condition([0],1));c.add('rz',[2],params=[-phi]);c.add('ry',[2],params=[-theta]);c.add('measure',[2],clbits=[2])
add('cluster-state-wire','Measurement-based quantum wire','Communication','Transport an input through a three-qubit cluster using measurements.',{'main':c},'After correcting the measurement byproducts, inverse preparation makes the output q2 read zero. This is a short measurement-based computing wire, not a universal compiler.')
variants={}
for steps in [1,2,4,8]:
 c=make(2,'ising_dimer')
 for q in [0,1]:c.add('h',[q])
 for _ in range(steps):
  c.add('rzz',[0,1],params=[2*1.2/steps])
  for q in [0,1]:c.add('rx',[q],params=[2*.7*1.2/steps])
 measure(c);variants['main' if steps==4 else f'steps_{steps}']=c
add('ising-trotter','Transverse-field Ising dimer','Physics','Compare product-formula time evolution at several Trotter resolutions.',variants,'Hamiltonian H=Z0Z1+0.7(X0+X1), time 1.2 in hbar=1 units. Noncommuting factors introduce Trotter error; more steps refine the approximation. This is a finite spin model.')
variants={}
for i,t in enumerate(np.linspace(0,math.pi/4,5)):
 c=make(2,'heisenberg_exchange');c.add('x',[0])
 for gate in ['rxx','ryy','rzz']:c.add(gate,[0,1],params=[2*float(t)])
 measure(c);variants['main' if i==2 else f'time_{i}']=c
add('heisenberg-exchange','Heisenberg exchange dynamics','Physics','Follow excitation exchange under a two-spin Heisenberg Hamiltonian.',variants,'H=X0X1+Y0Y1+Z0Z1. These three two-spin Pauli terms commute, so their product is exact. P(10)=sin(2t)^2 starting with q0 excited; counts use q0 rightmost.')
variants={}
for k,t in enumerate([0,.4,.8,1.2]):
 c=make(4,'single_excitation_walk');c.add('x',[0])
 for _ in range(8):
  for q in range(3):
   c.add('rxx',[q,q+1],params=[t/8]);c.add('ryy',[q,q+1],params=[t/8])
 measure(c);variants['main' if k==2 else f'time_{k}']=c
add('excitation-quantum-walk','Four-site excitation walk','Physics','Transport one excitation along an XY-coupled four-site chain.',variants,'H=sum_edges (XX+YY)/2 with hbar=1. Eight first-order Trotter steps approximate the propagator. Excitation number stays one; this is a small quantum walk, not atomistic molecular dynamics.')
variants={}
for k,t in enumerate([0,.4,.8,1.2]):
 for collective in [False,True]:
  c=make(3,'battery_charging')
  if collective:
   for q in range(3):c.add('h',[q])
   c.add('cx',[0,1]);c.add('cx',[1,2]);c.add('rz',[2],params=[2*t]);c.add('cx',[1,2]);c.add('cx',[0,1])
   for q in range(3):c.add('h',[q])
  else:
   for q in range(3):c.add('rx',[q],params=[2*t/3])
  measure(c);variants['main' if collective and k==2 else f'{"collective" if collective else "parallel"}_{k}']=c
add('quantum-battery','Three-cell quantum battery model','Energy','Compare local and idealised three-body charging under equal operator-norm bounds.',variants,'Battery energy is sum_q (I-Zq)/2. Local charging uses (X0+X1+X2)/3; collective charging uses X0X1X2. The latter assumes an ideal three-body interaction. This finite model does not demonstrate practical battery advantage or a materials prediction.')
variants={}
for i,angle in enumerate(np.linspace(-math.pi,math.pi,9)):
 c=make(2,'H2_reduced_model');c.add('x',[0]);c.add('ry',[1],params=[float(angle)]);c.add('cx',[1,0]);measure(c);variants['main' if i==4 else f'angle_{i}']=c
add('h2-energy-landscape','H₂ reduced-model energy landscape','Chemistry','Inspect a two-qubit state family and the documented electronic Hamiltonian.',variants,'The CSV includes independently computed expectation values of the supplied reduced H2 Hamiltonian. It excludes nuclear repulsion. Source runs prepare the chosen state; they do not perform a VQE optimisation loop. Use Algorithms > H2 VQE to retrain.',{'molecules/H2.xyz':'2\nH2 model geometry at 0.735 angstrom\nH 0 0 0\nH 0 0 .735\n','data/hamiltonian.json':json.dumps(H2_TERMS,indent=2)})
c=make(2,'molecule_linked_spin_model');c.add('x',[0]);c.add('rxx',[0,1],params=[.7]);c.add('ryy',[0,1],params=[.7]);measure(c)
add('molecule-spin-exchange','Molecule-linked spin exchange','Chemistry','Link an H₂ geometry to a two-spin exchange demonstration.',{'main':c},'The XYZ is a geometry display. The XY spin model is illustrative; it is not an electronic-structure or molecular-dynamics simulation of H2. In Code, expand Link molecule files to this run, select molecules/H2.xyz, then run to enable the Molecule result tab.',{'molecules/H2.xyz':'2\nGeometry display only, not a force field\nH 0 0 0\nH 0 0 .735\n'})
def fmap(x):
 c=make(2,'fidelity_feature_map')
 for q in [0,1]:c.add('h',[q]);c.add('ry',[q],params=[math.pi*x[q]])
 c.add('cz',[0,1])
 for q in [0,1]:c.add('rz',[q],params=[math.pi*x[q]**2])
 return c
c=fmap([.2,-.4]);b=fmap([-.3,.6])
for op in reversed(b.operations):c.add(op.gate,op.qubits,params=[-x for x in op.params] if op.params else [])
measure(c)
add('quantum-kernel-overlap','Quantum fidelity-kernel overlap','Machine learning','Measure a fidelity-kernel entry through an inverse feature map.',{'main':c},'P(00)=|<phi(b)|phi(a)>|² for the stated two-dimensional inputs. This project evaluates an actual kernel entry; it does not train a classifier. Use the Quantum kernel classifier algorithm for fitting and held-out evaluation.')
variants={}
for name,theta in [('main',.4),('shift_plus',.4+math.pi/2),('shift_minus',.4-math.pi/2)]:
 c=make(2,'parameter_shift');c.add('ry',[0],params=[.6]);c.add('ry',[1],params=[-.3]);c.add('ry',[0],params=[theta]);c.add('cx',[0,1]);measure(c);variants[name]=c
add('parameter-shift','Parameter-shift gradient lab','Machine learning','Estimate an exact rotation gradient from two shifted expectation values.',variants,'For the chosen RY parameter, derivative of <Z0> is (f(theta+pi/2)-f(theta-pi/2))/2. Compute <Z0> from even/odd rightmost-bit outcomes. Shot-based derivatives have uncertainty; the supplied reference uses exact simulator probabilities.')
from qstudio_quantum.algorithms import run_weighted_qaoa
p={'nodes':4,'edges':'0-1-1.0,1-2-2.0,2-3-1.0,3-0-2.0','layers':1,'max_iterations':60,'shots':512,'seed':42}
v=LIBRARY['weighted_qaoa'].variational(p);c=Circuit.from_dict(v['circuit'])
add('weighted-maxcut','Weighted Max-Cut QAOA circuit','Optimisation','Sample a weighted four-node cut with genuinely optimised reference parameters.',{'main':c},'Parameters were optimised while preparing this project; that reference optimisation is supplied as data. Running main.py samples the bound circuit and does not repeat training. Use Algorithms > Weighted QAOA with the supplied parameters to rerun the optimisation. The exact optimum for this graph is six.',{'data/optimisation_reference.json':json.dumps(v,indent=2),'data/parameters.json':json.dumps(p,indent=2)})
c=make(3,'swap_test');c.add('ry',[1],params=[.4]);c.add('ry',[2],params=[1.0]);c.add('h',[0]);c.add('cswap',[0,1,2]);c.add('h',[0]);measure(c)
add('swap-test','SWAP-test state similarity','Foundations','Estimate the squared overlap between two independently prepared states.',{'main':c},'For pure states, ancilla P(0)=(1+|<a|b>|²)/2. The other two measurements are included for inspection, but marginalise over them when interpreting the ancilla.')
assert len(PROJECTS)==30,len(PROJECTS)

LICENSE='''Copyright 2026 QIRIS Private Limited. Permission is granted to download, run, modify and reuse this sample project for education and research, including commercial research, with this notice retained. No trademark rights are granted. Provided as-is, without warranty. Third-party software retains its own licences. This licence applies to these original sample files, not to the Q-Studio application.\n'''
catalogue=[]
for project in PROJECTS:
 slug=project['id'];files={**project['files']};expected={};csvrows=[]
 for name,original in project['circuits'].items():
  c=copy.deepcopy(original)
  for op in c.operations:op.params=[eval_param(x,c.parameters) for x in op.params]
  c.parameters={};validate(c)
  source=generate(c,'qiskit');assert source.fidelity in ['exact','equivalent'],(slug,source.warnings)
  parsed=parse_source(source.code,'qiskit');assert parsed.circuit and parsed.fidelity in ['exact','equivalent'],(slug,parsed.to_dict())
  result=run(c,RunOptions(shots=256,seed=42));check=run(parsed.circuit,RunOptions(shots=256,seed=42))
  if result.get('probabilities') is not None:
   assert all(abs(p-check['probabilities'].get(bits,0))<1e-10 for bits,p in result['probabilities'].items()),slug
  else:assert result['counts']==check['counts'],slug
  if slug=='quantum-teleportation':assert all(bits[0]=='0' for bits in result['counts'])
  if slug in ['bit-flip-code','phase-flip-code']:assert all(bits[-1]=='0' for bits in result['counts'])
  if slug=='cluster-state-wire':assert all(bits[0]=='0' for bits in result['counts'])
  if slug=='entanglement-swapping':assert all(bits[0]==bits[-1] for bits in result['counts'])
  files[f'src/{name}.py']=source.code
  files[f'circuits/{name}.qsir.json']=json.dumps(c.to_dict(),indent=2)
  expected[name]={'circuit_hash':c.content_hash(),'source_sha256':hashlib.sha256(source.code.encode()).hexdigest(),'probabilities':result.get('probabilities'),'reference_counts_256_shots_seed_42':result['counts'],'state_available':result['state_available']}
  p1=sum(prob for bits,prob in (result.get('probabilities') or {}).items() if bits[-1]=='1')
  csvrows.append([name,p1 if result.get('probabilities') else '',1-2*p1 if result.get('probabilities') else ''])
  if slug=='h2-energy-landscape':expected[name]['electronic_energy_hartree']=expectation_pauli_sum(final_statevector(c,{}),2,H2_TERMS)
 text=io.StringIO();w=csv.writer(text);w.writerow(['variant','exact_probability_q0_one','exact_z0_expectation']);w.writerows(csvrows);files['data/variant_reference.csv']=text.getvalue()
 files['data/expected_results.json']=json.dumps({'schema':'qiris.project-reference/1','reference':'Ideal native simulator; generated at packaging time, not an imported completed user run','shots':256,'seed':42,'variants':expected},indent=2)
 files['LICENSE.txt']=LICENSE
 files['README.md']=f'''# {project['title']}\n\n{project['description']}\n\n## Run without a terminal\n1. Open Q-Studio Desktop 1.1.1 or later.\n2. Choose Projects > Import project, and select this ZIP.\n3. Open Code > src/main.py. Press Run.\n4. Open the successful run to inspect counts, circuit and available state views.\n5. Open another file in src/ to run an alternative setting.\n6. Use a recorded seed (42) and 256 or more shots when comparing the saved reference.\n\n## Scientific scope\n{project['notes']}\n\n## Data and reproducibility\nAll circuit inputs are defined in this archive. Reference JSON and CSV are ideal calculations made during packaging, not claims of hardware measurement. No internet, external AI API or terminal is needed for source simulation. Framework code is statically converted into Q-Studio's native simulator; the Qiskit SDK itself is not required. Dynamic circuits do not have a unique final statevector.\n\nCurrent Desktop free-plan project limits still apply. Import selected projects as needed; the library bundle contains individual archives rather than one 30-project import.\n\n## Explore\nChange one angle or measurement basis, rerun, and compare the new result with the original. Keep source/seed metadata with your conclusions. Ask the local Copilot about the selected run after installing its model. Review generated explanations scientifically.\n'''
 archive=OUT/f'{slug}.qstudio.zip'
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  z.writestr('manifest.json',json.dumps({'format':'qstudio-project','format_version':1,'project':{'name':project['title'],'description':project['description'],'framework':'qiskit'}}))
  for name,content in files.items():z.writestr(name if name.startswith('circuits/') else 'files/'+name,content)
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 catalogue.append({'id':slug,'title':project['title'],'category':project['category'],'description':project['description'],'scope':project['notes'],'variants':len(expected),'qubits':project['circuits']['main'].num_qubits,'filename':archive.name,'bytes':archive.stat().st_size,'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'tested':True,'version':'2026.12'})
 print('VERIFIED',slug,len(expected),flush=True)
(ROOT/'data/projects.json').write_text(json.dumps(catalogue,indent=2)+'\n')
with zipfile.ZipFile(OUT/'qiris-30-project-library.zip','w',zipfile.ZIP_STORED) as z:
 for item in catalogue:z.write(OUT/item['filename'],item['filename'])
 z.writestr('START_HERE.txt','Extract this outer ZIP. Import one .qstudio.zip at a time through Projects > Import project. Read each project README. All projects are educational/research demonstrations with explicit scope; reference data is labelled.\n')
(ROOT/'data/project-verification.json').write_text(json.dumps({'projects':len(catalogue),'source_variants':sum(p['variants'] for p in catalogue),'method':'Generate QSIR, validate, generate Qiskit, statically parse back and compare actual simulation outputs with the same seed','records':catalogue},indent=2)+'\n')
