#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2ae7e9d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Numeric/AD/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.AD (the ad package): derivatives of functions, by automatic
differentiation. The functions are ordinary ones, which are given numbers that work
out derivatives as they're computed with.

    from prelude import sin, exp
    from prelude.Numeric.AD import *

    diff(x => x ** 2 + sin(x), 0.0) == 1.0
    grad((def ([x, y]) => x * y ** 2), [3, 2]) == [4, 12]
    jacobian((def ([x, y]) => (x + y, x * y)), [3, 2]) == ([1, 1], [2, 3])
    hessian((def ([x, y]) => x * y ** 2), [3, 2]) == [[0, 4], [4, 6]]
    diffs(x => x ** 3, 2) |> list == [8, 12, 12, 6]
    list(taylor(exp, 0.0, 1.0)[:20]) |> sum == exp(1.0)

These derivatives are exact, up to rounding: there's no step size. A function can
do anything, including take branches and recurse, as long as it's numbers and the
prelude's functions of them that it uses (sin and sqrt from the prelude, and not
from Python's math, which only takes floats). It can also call these functions
itself. What takes and gives several numbers does so in any Traversable: a list, a
tuple, a mapping, or a V3 from prelude.Linear.

A trailing _ is Haskell's ', for the functions that give the value too: diff_(f, x)
is (f(x), the derivative).

Numeric.AD.Newton solves equations and finds minimums, with derivatives.

grad and jacobian work backwards (in "reverse mode"), so they take about as long as
f does for however many numbers it takes. diff, du, and jacobianT work forwards, and
don't keep anything, and are for one variable or a few. diffs, dus, and taylor give
all orders of derivatives, only computed as they're looked at.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.Numeric.AD.Derivatives import auto  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diff  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diff_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffF  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffF_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffs  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffs0  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffsF  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import diffs0F  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import taylor  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import taylor0  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import maclaurin  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import maclaurin0  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import du  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import du_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import duF  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import duF_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import dus  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import dus0  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import dusF  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import dus0F  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import grad  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import grad_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import gradWith  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import gradWith_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import grads  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobian  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobian_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobianWith  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobianWith_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobians  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobianT  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jacobianWithT  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessian  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessian_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessianF  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessianF_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessianProduct  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import hessianProduct_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import vgrad  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import vgrad_  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import vgrads  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import Jet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import headJet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import tailJet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import jet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import unjet  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Derivatives import AD  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Numeric.AD.Newton import gradientDescent  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Numeric.AD.Newton import gradientAscent  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Numeric.AD.Newton import stochasticGradientDescent  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Numeric.AD.Newton import conjugateGradientDescent  # NOQA (re-exported)  #84 (line in Coconut source)
from prelude.Numeric.AD.Newton import conjugateGradientAscent  # NOQA (re-exported)  #84 (line in Coconut source)


__all__ = [  #93 (line in Coconut source)
    "auto",  #94 (line in Coconut source)
    "diff",  #95 (line in Coconut source)
    "diff_",  #96 (line in Coconut source)
    "diffF",  #97 (line in Coconut source)
    "diffF_",  #98 (line in Coconut source)
    "diffs",  #99 (line in Coconut source)
    "diffs0",  #100 (line in Coconut source)
    "diffsF",  #101 (line in Coconut source)
    "diffs0F",  #102 (line in Coconut source)
    "taylor",  #103 (line in Coconut source)
    "taylor0",  #104 (line in Coconut source)
    "maclaurin",  #105 (line in Coconut source)
    "maclaurin0",  #106 (line in Coconut source)
    "du",  #107 (line in Coconut source)
    "du_",  #108 (line in Coconut source)
    "duF",  #109 (line in Coconut source)
    "duF_",  #110 (line in Coconut source)
    "dus",  #111 (line in Coconut source)
    "dus0",  #112 (line in Coconut source)
    "dusF",  #113 (line in Coconut source)
    "dus0F",  #114 (line in Coconut source)
    "grad",  #115 (line in Coconut source)
    "grad_",  #116 (line in Coconut source)
    "gradWith",  #117 (line in Coconut source)
    "gradWith_",  #118 (line in Coconut source)
    "grads",  #119 (line in Coconut source)
    "jacobian",  #120 (line in Coconut source)
    "jacobian_",  #121 (line in Coconut source)
    "jacobianWith",  #122 (line in Coconut source)
    "jacobianWith_",  #123 (line in Coconut source)
    "jacobians",  #124 (line in Coconut source)
    "jacobianT",  #125 (line in Coconut source)
    "jacobianWithT",  #126 (line in Coconut source)
    "hessian",  #127 (line in Coconut source)
    "hessian_",  #128 (line in Coconut source)
    "hessianF",  #129 (line in Coconut source)
    "hessianF_",  #130 (line in Coconut source)
    "hessianProduct",  #131 (line in Coconut source)
    "hessianProduct_",  #132 (line in Coconut source)
    "vgrad",  #133 (line in Coconut source)
    "vgrad_",  #134 (line in Coconut source)
    "vgrads",  #135 (line in Coconut source)
    "Jet",  #136 (line in Coconut source)
    "headJet",  #137 (line in Coconut source)
    "tailJet",  #138 (line in Coconut source)
    "jet",  #139 (line in Coconut source)
    "unjet",  #140 (line in Coconut source)
    "AD",  #141 (line in Coconut source)
    "gradientDescent",  #142 (line in Coconut source)
    "gradientAscent",  #143 (line in Coconut source)
    "stochasticGradientDescent",  #144 (line in Coconut source)
    "conjugateGradientDescent",  #145 (line in Coconut source)
    "conjugateGradientAscent"]  #146 (line in Coconut source)
