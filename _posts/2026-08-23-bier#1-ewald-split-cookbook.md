---
layout: post
title:  a post with formatting and links
date:   2015-03-15 16:40:16
description: march & april, looking forward to summer
tags: formatting links
categories: sample-posts
---

# BIER: Volume I Issue 1
## An Ewald Split Cookbook

... intro ...
... TODO: stokes dmk fligs M and R definition, why? ...

Algebraically, Ewald summation splits a kernel operator $\boldsymbol{K} = \gamma\star\boldsymbol{K} + (1-\gamma)\star \boldsymbol{K}$ into a mollified kernel $\boldsymbol{M} = (1-\gamma)\star\boldsymbol{K}$, a smooth operator with spectral decay, and a residual kernel $\boldsymbol{R} = \gamma \star \boldsymbol{K}$, which has compact support when resolved to any finite precision; $\gamma$ is the *mollifier*, an even function on $[-1,1]$ with $\gamma(0)=1$ (other regularity constrains may be enforced for specific kernels). For kernels with known representation in Fourier space, it is convenient to derive the residual kernel via its Fourier representation $\widehat{\boldsymbol{R}} = \widehat{\gamma}\widehat{\boldsymbol{K}}$; in cases where the kernel has a singularity in Fourier space (e.g., power kernels $1/r^\alpha$), Jiang and Greengard [[3; Section 4.6]](#ref3) propose a procedure to numerically calculate $\boldsymbol{R}$ by setting $\widehat\gamma=0$ outside some cutoff radius $r_c$ and computing the inverse radial Fourier transform with a quadrature rule.


For a representative example, consider Ewald's original split [[1]](#ref1) of the Poisson Kernel $\boldsymbol{K} = \frac{1}{4\pi r}$, which takes[^1] $\gamma = \frac{1}{\xi\sqrt{\pi}}\exp(-r^2/\xi^2)$, hence $\boldsymbol{M} = \frac{\mathrm{erfc}(r/\xi)}{4\pi r}$ $\boldsymbol{R} = \frac{\mathrm{erf}(r/\xi)}{4\pi r}$; in Fourier space, the residual kernel is given by $\widehat{\boldsymbol{R}}= \exp(-k^2\xi^2/4)/{k^2}$, where $\widehat{\gamma} = \exp(-k^2\xi^2/4)$ and $\widehat{\boldsymbol{K}} = 1/k^2$. 



[^1]: Ewald's original paper has no such mentions of an algebraic split; our understanding as such is *ex post facto*.

# References
<a id="ref1"></a>[1] Ewald, P.P. (1921), Die Berechnung optischer und    elektrostatischer Gitterpotentiale. Ann. Phys., 369: 253-287. https://doi.org/10.1002/andp.19213690304

<a id="ref2"></a>[2] Ludvig af Klinteberg, Leslie Greengard, Shidong Jiang, Anna-Karin Tornberg,
Fast summation of Stokes potentials using a new kernel-splitting in the DMK framework, Journal of Computational Physics, Volume 559, 2026, 114892, ISSN 0021-9991, https://doi.org/10.1016/j.jcp.2026.114892.

<a id="ref3"></a>[3] Jiang, S. and Greengard, L. (2025), A dual-space multilevel kernel-splitting framework for discrete and continuous convolution. Comm. Pure Appl. Math., 78: 1086-1143. https://doi.org/10.1002/cpa.22240


