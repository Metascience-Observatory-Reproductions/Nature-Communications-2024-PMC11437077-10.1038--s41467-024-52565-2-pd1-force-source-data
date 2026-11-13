% Regenerate the cells of the Source Data workbook of Li et al. (2024), Nat Commun 15:8339, that
% equal MATLAB's default random stream, and compare each with the published value. Runs in
% MATLAB and in GNU Octave.
%
% In MATLAB this is the whole recipe: rng(0) (the default generator), z = randn(16000,1), then for
% each column block x = A + B*z(stream0+(0:n-1)), reflected at the lower bound lb (abs for lb = 0),
% rounded to whole numbers and divided by 85.207153 (not on sheet Fig3d), printed to 7 significant
% digits. It also checks that MATLAB's randn equals the values stored in matlab_randn_seed0.csv.
% Octave's randn uses a different transform, so under Octave the randn values are read from
% matlab_randn_seed0.csv (exported from MATLAB R2026b).

e = dlmread('matlab_randn_seed0.csv', ',', 1, 0);
if exist('OCTAVE_VERSION', 'builtin')
  z = e(:, 2);
  src = 'Octave: randn values read from matlab_randn_seed0.csv';
else
  rng(0);
  z = randn(16000, 1);
  fprintf('MATLAB randn equals matlab_randn_seed0.csv: %d\n', isequal(z, e(:, 2)));
  src = 'MATLAB: rng(0); randn';
end

% sheet, column, first row, n, stream0 (0-based), A, B, lb, scaled
blocks = {
 'Fig.2c','B',73,34,1000,8926,3014,0,1; 'Fig.2c','B',20,40,8000,9000,2600,0,1;
 'Fig.2c','C',75,46,13099,7482,3235,0,1; 'Fig.2c','D',27,31,4000,11000,4200,0,1;
 'Fig.2c','D',71,44,15000,10000,3435,0,1; 'Fig.2c','E',29,31,5000,4000,1500,0,1;
 'Fig.2c','E',80,40,14099,6000,3235,0,1; 'Fig.2c','F',32,31,7000,7368,3377,0,1;
 'Fig.3c','D',31,30,13000,3496,1435,0,1; 'Fig.3c','E',14,46,15000,3696,1435,0,1;
 'Fig.3c','F',16,47,9000,1683,735,0,1; 'Fig.3c','G',13,45,11000,1683,935,0,1;
 'Fig3d','D',31,30,12000,2500,1800,0,0; 'Fig3d','E',14,46,14000,7100,2800,0,0;
 'Fig3d','F',16,47,8000,524,444,0,0; 'Fig3d','G',13,48,10000,1124,943,0,0;
 'Fig.6i','A',17,44,1000,11950,5173,0,1; 'Fig.6i','B',18,42,3000,8083,2135,0,1;
 'Fig.6i','C',18,43,5000,6083,2135,0,1; 'Fig.6i','D',18,43,7000,5083,2435,0,1;
 'Fig.6j','A',17,44,1000,11950,5173,0,1; 'Fig.6j','B',18,42,3000,8083,2135,0,1;
 'Fig.6j','C',18,43,5000,6083,2135,0,1; 'Fig.6j','D',18,43,7000,5083,2435,0,1;
 'Fig.S3b','B',17,45,0,11626,4914,1000,1; 'Fig.S3b','C',19,31,9060,8825,5635,0,1;
 'Fig.S3b','D',16,48,11000,12788,5968,0,1; 'Fig.S3b','E',22,39,10147,8925,3235,0,1;
 'Fig.S3b','F',16,43,12000,12934,5968,0,1; 'Fig.S3b','G',17,34,1000,8926,3014,0,1;
 'Fig.S3b','H',18,46,13099,7482,3235,0,1; 'Fig.S3b','I',17,44,15000,10000,3435,0,1;
 'Fig.S3b','J',24,40,14099,6000,3235,0,1};

% published values: first five fields of each line are sheet,cell,row,column,published
pub = containers.Map();
fid = fopen('PMC11437077-pd1-force-source-data.csv', 'r');
fgetl(fid);
while true
  ln = fgetl(fid);
  if ~ischar(ln), break; end
  f = strsplit(ln, ',');
  pub([f{1} '|' f{2}]) = str2double(f{5});
end
fclose(fid);

ok = 0; total = 0;
for b = 1:size(blocks, 1)
  sheet = blocks{b,1}; col = blocks{b,2}; r0 = blocks{b,3}; n = blocks{b,4};
  st = blocks{b,5}; A = blocks{b,6}; B = blocks{b,7}; lb = blocks{b,8}; scaled = blocks{b,9};
  for i = 0:n-1
    x = A + B*z(st + i + 1);
    if x < lb, x = 2*lb - x; end
    if scaled, g = floor(x + 0.5) / 85.207153; else g = x; end
    p = pub([sheet '|' col num2str(r0 + i)]);
    total = total + 1;
    if str2double(sprintf('%.7g', g)) == p
      ok = ok + 1;
    else
      fprintf('MISMATCH %s %s%d: published %.10g, generated %.15g\n', sheet, col, r0 + i, p, g);
    end
  end
end
fprintf('%s\n', src);
fprintf('%d of %d cells reproduced at the printed precision (7 significant digits)\n', ok, total);
