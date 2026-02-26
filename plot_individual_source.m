addpath(genpath('~/software/chunkie/'));


% In meters
halfside = 5;

n_pixels = 256;

x = linspace(-halfside, halfside, n_pixels);
y = linspace(-halfside, halfside, n_pixels);
[X, Y] = meshgrid(x, y);

% Wavenumber in 1/m
k = 2 * pi / 3.3761;

% Source D. cerebrum is at center of grid.
src_pts = [0 0].';
targ_pts = [X(:) Y(:)].';

uin_evals = helmholtz_kernel(src_pts, targ_pts, k);
uin_evals = reshape(uin_evals, [n_pixels n_pixels]);

max_abs = max(abs(uin_evals(:)));

ticks = linspace(-halfside, halfside, 5);

p_wrap = vertcat(parula,flipud(parula));
figure(1);

ax(1) = subplot(1,2,1);
imshow(abs(uin_evals), [0 max_abs]);
colormap(ax(1), "pink");
colorbar;
title("Amplitude of $u_{ \textrm{in} , i }$", 'Interpreter','latex');
xticks(ticks);
yticks(ticks);


ax(2) = subplot(1,2,2);
im_2 = imshow(angle(uin_evals), [-pi pi]); 
colormap(ax(2), p_wrap); 
colorbar;
title("Phase of $u_{ \textrm{in} , i }$", 'Interpreter', 'latex');

