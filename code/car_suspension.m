% Quarter-car step responses for the Modeling chapter.
% Adapted from AA312.Winter.2026/code/car_suspension.m.
% Requires Control System Toolbox. Run this script to regenerate both figures.

%% Model and road input
% [model]
m = 280;           % Sprung mass (kg)
mw = 32;           % Unsprung mass (kg)
kw = 175000;       % Tire stiffness (N/m)
roadHeight = 0.1;  % Road step height (m)
t = (0:0.001:4)';  % Time samples (s)

s = tf('s');
G = @(k,b) kw*(b*s + k) / ...
    (m*mw*s^4 + b*(m + mw)*s^3 + ...
     (m*(k + kw) + mw*k)*s^2 + b*kw*s + k*kw);
% Plot styles for the comparisons below.
colors = [0.114 0.306 0.847; 0.604 0.204 0.071; 0.082 0.502 0.239];
styles = {'-', '--', '-.'};
% [/model]

outputDir = fullfile(fileparts(mfilename('fullpath')), '..', 'figs');
if ~exist(outputDir, 'dir')
    mkdir(outputDir);
end

%% Compare damping coefficients at fixed suspension stiffness
% [damping]
k = 15000;                       % Suspension stiffness (N/m)
bValues = [500, 1000, 5000];       % Damping coefficients (N s/m)
figDamping = figure('Color', [0.973 0.980 0.988], ...
    'Position', [100 100 900 470]);
ax = axes(figDamping);
hold(ax, 'on');
for j = 1:numel(bValues)
    b = bValues(j);
    y = step(roadHeight*G(k,b), t);
    plot(ax, t, y, 'Color', colors(j,:), 'LineStyle', styles{j}, ...
        'LineWidth', 1.9, 'DisplayName', sprintf('$b=%g$ N s/m', b));
end
yline(ax, roadHeight, ':', 'DisplayName', 'Final chassis height');
xlabel(ax, 'Time (s)'); ylabel(ax, 'Chassis displacement (m)');
legend(ax, 'show', 'Interpreter', 'latex'); grid(ax, 'on');
% [/damping]
finish_plot(ax, 'Varying damping: $k=15000$ N/m');
save_plot(figDamping, fullfile(outputDir, 'quarter-car-step-damping'));

%% Compare suspension stiffnesses at fixed damping
% [stiffness]
b = 500;                         % Damping coefficient (N s/m)
kValues = [10000, 15000];         % Suspension stiffnesses (N/m)
figStiffness = figure('Color', [0.973 0.980 0.988], ...
    'Position', [100 100 900 470]);
ax = axes(figStiffness);
hold(ax, 'on');
for j = 1:numel(kValues)
    k = kValues(j);
    y = step(roadHeight*G(k,b), t);
    plot(ax, t, y, 'Color', colors(j,:), 'LineStyle', styles{j}, ...
        'LineWidth', 1.9, 'DisplayName', sprintf('$k=%g$ N/m', k));
end
yline(ax, roadHeight, ':', 'DisplayName', 'Final chassis height');
xlabel(ax, 'Time (s)'); ylabel(ax, 'Chassis displacement (m)');
legend(ax, 'show', 'Interpreter', 'latex'); grid(ax, 'on');
% [/stiffness]
finish_plot(ax, 'Varying suspension stiffness: $b=500$ N s/m');
save_plot(figStiffness, fullfile(outputDir, 'quarter-car-step-stiffness'));

%% Check the four parameter combinations from the original script
cases = [15000 1000; 15000 5000; 15000 500; 10000 500];
fprintf('      k       b     peak (m)   peak time (s)   final value (m)\n');
for j = 1:size(cases,1)
    k = cases(j,1);
    b = cases(j,2);
    sys = G(k,b);
    assert(abs(dcgain(sys)-1) < 1e-10, 'Expected unit static gain.');
    assert(all(real(pole(sys)) < 0), 'Expected stable poles.');
    y = step(roadHeight*sys, t);
    assert(abs(y(1)) < 1e-10, 'Expected zero initial chassis displacement.');
    [peak, index] = max(y);
    fprintf('%7g %7g   %10.5f   %12.3f   %15.3f\n', ...
        k, b, peak, t(index), roadHeight*dcgain(sys));
end
fprintf('Saved quarter-car step-response figures to %s\n', outputDir);

function finish_plot(ax, heading)
    reference = findobj(ax, 'Type', 'constantline');
    set(reference, 'Color', [0.28 0.33 0.41], 'LineWidth', 1.5);
    xlabel(ax, 'Time $t$ (s)', 'Interpreter', 'latex', 'FontSize', 18);
    ylabel(ax, 'Chassis displacement $y(t)$ (m)', 'Interpreter', 'latex', 'FontSize', 18);
    title(ax, heading, 'FontWeight', 'normal', 'Interpreter', 'latex', 'FontSize', 18);
    legend(ax, 'Location', 'southoutside', 'Interpreter', 'latex', ...
        'NumColumns', 2, 'Box', 'off', 'FontSize', 16);
    set(ax, 'FontSize', 16, 'Color', 'white', 'Box', 'off', ...
        'XLim', [0 4], 'YLim', [0 0.19], 'YTick', 0:0.05:0.15, ...
        'GridColor', [0.6 0.65 0.7], 'GridAlpha', 0.25);
    grid(ax, 'on');
end

function save_plot(fig, fileBase)
    set(fig, 'PaperPositionMode', 'auto', 'InvertHardcopy', 'off');
    print(fig, [fileBase '.svg'], '-dsvg', '-painters');
    print(fig, [fileBase '.png'], '-dpng', '-r180');
end
