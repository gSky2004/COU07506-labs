% COU 07506, Task 1.4. Run in GNU Octave.
n = -5:10;
u = double(n >= 0);
sequences = [double(n == 0); u; n .* u; (0.8 .^ n) .* u];
names = {'Unit impulse', 'Unit step', 'Unit ramp', 'Decay (a = 0.8)'};
figure;
for i = 1:4
  subplot(2, 2, i);
  stem(n, sequences(i,:));
  title(names{i});
  xlabel('n (samples)');
  ylabel('Amplitude (a.u.)');
  grid on;
end
assert(isequal(sequences(:,6), [1; 1; 0; 1]));
