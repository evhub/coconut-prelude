#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87acefbc

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Ratio.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Ratio: rational numbers (Python's fractions.Fraction).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



from fractions import Fraction  #5 (line in Coconut source)

from prelude.base.num import Rational  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.base.num import over  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.base.num import toRational  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.base.operators import _coconut_op_U25_U25  # NOQA (re-exported)  #8 (line in Coconut source)


Ratio = Fraction  #11 (line in Coconut source)


def numerator(x: Fraction) -> int:  #14 (line in Coconut source)
    """
    numerator :: Ratio a -> a
    """  #17 (line in Coconut source)
    return x.numerator  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numerator)  #14 (line in Coconut source)


def denominator(x: Fraction) -> int:  #21 (line in Coconut source)
    """
    denominator :: Ratio a -> a
    """  #24 (line in Coconut source)
    return x.denominator  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(denominator)  #21 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    def _simplest_between(n: int, d: int, n2: int, d2: int) -> Fraction:  #28 (line in Coconut source)
        """The simplest rational in [n/d, n2/d2], assuming 0 < n/d < n2/d2."""  #28 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    @_coconut_tco  #28 (line in Coconut source)
    @_coconut_match_params('0 n, d, n2, d2', {"n": 'int', "d": 'int', "n2": 'int', "d2": 'int', "return": 'Fraction'})  #29 (line in Coconut source)
    def _simplest_between(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)
        """The simplest rational in [n/d, n2/d2], assuming 0 < n/d < n2/d2."""  #28 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #28 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #28 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #28 (line in Coconut source)
        if TYPE_CHECKING:  #28 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_n2 = _coconut_sentinel  #31 (line in Coconut source)
            _coconut_match_set_name_d2 = _coconut_sentinel  #31 (line in Coconut source)
            if TYPE_CHECKING:  #31 (line in Coconut source)
                n = _coconut_sentinel  #31 (line in Coconut source)
                d = _coconut_sentinel  #31 (line in Coconut source)
                n2 = _coconut_sentinel  #31 (line in Coconut source)
                d2 = _coconut_sentinel  #31 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d2" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n2")  #31 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d2")  #31 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #31 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_1  #31 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_2  #31 (line in Coconut source)
                _coconut_match_set_name_d2 = _coconut_match_temp_3  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #31 (line in Coconut source)
                    n = _coconut_match_set_name_n  #31 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #31 (line in Coconut source)
                    d = _coconut_match_set_name_d  #31 (line in Coconut source)
                if _coconut_match_set_name_n2 is not _coconut_sentinel:  #31 (line in Coconut source)
                    n2 = _coconut_match_set_name_n2  #31 (line in Coconut source)
                if _coconut_match_set_name_d2 is not _coconut_sentinel:  #31 (line in Coconut source)
                    d2 = _coconut_match_set_name_d2  #31 (line in Coconut source)
            if _coconut_match_check_0 and not (n % d == 0):  #31 (line in Coconut source)
                _coconut_match_check_0 = False  #31 (line in Coconut source)

            if _coconut_match_check_0:  #31 (line in Coconut source)

                    if TYPE_CHECKING:  #31 (line in Coconut source)
                        assert n % d == 0  #31 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(n // d)  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #32 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #32 (line in Coconut source)
            _coconut_match_set_name_n2 = _coconut_sentinel  #32 (line in Coconut source)
            _coconut_match_set_name_d2 = _coconut_sentinel  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                n = _coconut_sentinel  #32 (line in Coconut source)
                d = _coconut_sentinel  #32 (line in Coconut source)
                n2 = _coconut_sentinel  #32 (line in Coconut source)
                d2 = _coconut_sentinel  #32 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d2" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #32 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #32 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n2")  #32 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d2")  #32 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_4  #32 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_5  #32 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_6  #32 (line in Coconut source)
                _coconut_match_set_name_d2 = _coconut_match_temp_7  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #32 (line in Coconut source)
                    n = _coconut_match_set_name_n  #32 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #32 (line in Coconut source)
                    d = _coconut_match_set_name_d  #32 (line in Coconut source)
                if _coconut_match_set_name_n2 is not _coconut_sentinel:  #32 (line in Coconut source)
                    n2 = _coconut_match_set_name_n2  #32 (line in Coconut source)
                if _coconut_match_set_name_d2 is not _coconut_sentinel:  #32 (line in Coconut source)
                    d2 = _coconut_match_set_name_d2  #32 (line in Coconut source)
            if _coconut_match_check_0 and not (n // d != n2 // d2):  #32 (line in Coconut source)
                _coconut_match_check_0 = False  #32 (line in Coconut source)
# n/d = q + 1/(d/r), so continue with the reciprocals of the fractional parts
            if _coconut_match_check_0:  #32 (line in Coconut source)

                    if TYPE_CHECKING:  #32 (line in Coconut source)
                        assert n // d != n2 // d2  #32 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(n // d + 1)  #32 (line in Coconut source)


        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_match_set_name_n2 = _coconut_sentinel  #34 (line in Coconut source)
            _coconut_match_set_name_d2 = _coconut_sentinel  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #34 (line in Coconut source)
                n = _coconut_sentinel  #34 (line in Coconut source)
                d = _coconut_sentinel  #34 (line in Coconut source)
                n2 = _coconut_sentinel  #34 (line in Coconut source)
                d2 = _coconut_sentinel  #34 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("n2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d2" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #34 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #34 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("n2")  #34 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d2")  #34 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_8  #34 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_9  #34 (line in Coconut source)
                _coconut_match_set_name_n2 = _coconut_match_temp_10  #34 (line in Coconut source)
                _coconut_match_set_name_d2 = _coconut_match_temp_11  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #34 (line in Coconut source)
                    n = _coconut_match_set_name_n  #34 (line in Coconut source)
                if _coconut_match_set_name_d is not _coconut_sentinel:  #34 (line in Coconut source)
                    d = _coconut_match_set_name_d  #34 (line in Coconut source)
                if _coconut_match_set_name_n2 is not _coconut_sentinel:  #34 (line in Coconut source)
                    n2 = _coconut_match_set_name_n2  #34 (line in Coconut source)
                if _coconut_match_set_name_d2 is not _coconut_sentinel:  #34 (line in Coconut source)
                    d2 = _coconut_match_set_name_d2  #34 (line in Coconut source)

            if _coconut_match_check_0:  #34 (line in Coconut source)

                    inner = _simplest_between(d2, n2 % d2, d, n % d)  #35 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(n // d * inner.numerator + inner.denominator, inner.numerator)  #36 (line in Coconut source)



        if _coconut_match_check_0 is False:  #28 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simplest_between:', _coconut_match_args)  #28 (line in Coconut source)




if TYPE_CHECKING:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def _simplest(x: Fraction, y: Fraction) -> Fraction:  #39 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Fraction', "y": 'Fraction', "return": 'Fraction'})  #40 (line in Coconut source)
    def _simplest(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #39 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #39 (line in Coconut source)
        while True:  #39 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #41 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    x = _coconut_sentinel  #41 (line in Coconut source)
                    y = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #41 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #41 (line in Coconut source)
                        x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #41 (line in Coconut source)
                        y = _coconut_match_set_name_y  #41 (line in Coconut source)
                if _coconut_match_check_1 and not (y < x):  #41 (line in Coconut source)
                    _coconut_match_check_1 = False  #41 (line in Coconut source)

                if _coconut_match_check_1:  #41 (line in Coconut source)

                        if TYPE_CHECKING:  #41 (line in Coconut source)
                            assert y < x  #41 (line in Coconut source)
                        try:  #41 (line in Coconut source)
                            _coconut_tre_check_0 = _simplest is _coconut_recursive_func_0  #41 (line in Coconut source)
                        except _coconut.NameError:  #41 (line in Coconut source)
                            _coconut_tre_check_0 = False  #41 (line in Coconut source)
                        if _coconut_tre_check_0:  #41 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y, x)  #41 (line in Coconut source)
                            continue  #41 (line in Coconut source)
                        else:  #41 (line in Coconut source)
                            return _coconut_tail_call_of(_simplest)(y, x)  #41 (line in Coconut source)


            if not _coconut_match_check_1:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #42 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    x = _coconut_sentinel  #42 (line in Coconut source)
                    y = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #42 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #42 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_15  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_1 = True  #42 (line in Coconut source)
                if _coconut_match_check_1:  #42 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #42 (line in Coconut source)
                        x = _coconut_match_set_name_x  #42 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #42 (line in Coconut source)
                        y = _coconut_match_set_name_y  #42 (line in Coconut source)
                if _coconut_match_check_1 and not (x == y):  #42 (line in Coconut source)
                    _coconut_match_check_1 = False  #42 (line in Coconut source)

                if _coconut_match_check_1:  #42 (line in Coconut source)

                        if TYPE_CHECKING:  #42 (line in Coconut source)
                            assert x == y  #42 (line in Coconut source)
                        return x  #42 (line in Coconut source)

            if not _coconut_match_check_1:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #43 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #43 (line in Coconut source)
                if TYPE_CHECKING:  #43 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                    x = _coconut_sentinel  #43 (line in Coconut source)
                    y = _coconut_sentinel  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #43 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #43 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_17  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_1 = True  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #43 (line in Coconut source)
                        x = _coconut_match_set_name_x  #43 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #43 (line in Coconut source)
                        y = _coconut_match_set_name_y  #43 (line in Coconut source)
                if _coconut_match_check_1 and not (x > 0):  #43 (line in Coconut source)
                    _coconut_match_check_1 = False  #43 (line in Coconut source)

                if _coconut_match_check_1:  #43 (line in Coconut source)

                        if TYPE_CHECKING:  #43 (line in Coconut source)
                            assert x > 0  #43 (line in Coconut source)
                        return _coconut_tail_call_of(_simplest_between)(x.numerator, x.denominator, y.numerator, y.denominator)  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #44 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                    x = _coconut_sentinel  #44 (line in Coconut source)
                    y = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #44 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #44 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_19  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #44 (line in Coconut source)
                        x = _coconut_match_set_name_x  #44 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #44 (line in Coconut source)
                        y = _coconut_match_set_name_y  #44 (line in Coconut source)
                if _coconut_match_check_1 and not (y < 0):  #44 (line in Coconut source)
                    _coconut_match_check_1 = False  #44 (line in Coconut source)

                if _coconut_match_check_1:  #44 (line in Coconut source)

                        if TYPE_CHECKING:  #44 (line in Coconut source)
                            assert y < 0  #44 (line in Coconut source)
                        return -_simplest_between(-y.numerator, y.denominator, -x.numerator, x.denominator)  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_1 = True  #45 (line in Coconut source)

                if _coconut_match_check_1:  #45 (line in Coconut source)

                        return _coconut_tail_call_of(Fraction)(0)  #45 (line in Coconut source)



            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _simplest:', _coconut_match_args)  #39 (line in Coconut source)
            return None  #39 (line in Coconut source)

    _coconut_recursive_func_0 = _simplest  #39 (line in Coconut source)



@_coconut_tco  #48 (line in Coconut source)
def approxRational(x: _coconut.typing.Union[float, Fraction, int], eps: _coconut.typing.Union[float, Fraction, int]) -> Fraction:  #48 (line in Coconut source)
    """
    approxRational :: RealFrac a => a -> a -> Rational
    -- the simplest rational within eps of x
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(toRational(x) - toRational(eps), toRational(x) + toRational(eps))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approxRational)  #48 (line in Coconut source)


__all__ = ["Ratio", "Rational", "over", "_coconut_op_U25_U25", "numerator", "denominator", "approxRational"]  #56 (line in Coconut source)
