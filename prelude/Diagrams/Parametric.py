#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc2426b0

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Diagrams/Parametric.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Parametric (the diagrams-lib package): things that are functions of
a number from 0 to 1, such as the points along a trail.

A type of your own defines __atParam__, and perhaps __domainLower__,
__domainUpper__, __atStart__, __atEnd__, __splitAtParam__, __section__,
__reverseDomain__, __arcLengthBounded__, and __arcLengthToParam__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.instances import defines  #12 (line in Coconut source)
from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.instances import noInstance  #12 (line in Coconut source)


#: stdTolerance :: Fractional a => a
#: -- how close lengths are when nothing else is asked for
stdTolerance = 1e-6  #17 (line in Coconut source)


@_coconut_tco  #20 (line in Coconut source)
def atParam(x: T.Any, t: float) -> T.Any:  #20 (line in Coconut source)
    """
    atParam :: Parametric p => p -> N p -> Codomain p (N p)
    """  #23 (line in Coconut source)
    if (defines)(x, "__atParam__"):  #24 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__atParam__"))(t)  #24 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Parametric", x)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atParam)  #20 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def domainLower(x: T.Any) -> float:  #27 (line in Coconut source)
    """
    domainLower :: DomainBounds p => p -> N p
    """  #30 (line in Coconut source)
    if (defines)(x, "__domainLower__"):  #31 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__domainLower__"))()  #31 (line in Coconut source)
    return 0  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainLower)  #27 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def domainUpper(x: T.Any) -> float:  #34 (line in Coconut source)
    """
    domainUpper :: DomainBounds p => p -> N p
    """  #37 (line in Coconut source)
    if (defines)(x, "__domainUpper__"):  #38 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__domainUpper__"))()  #38 (line in Coconut source)
    return 1  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainUpper)  #34 (line in Coconut source)


def domainBounds(x: T.Any) -> (_coconut.typing.Tuple[float, float]):  #41 (line in Coconut source)
    """
    domainBounds :: DomainBounds p => p -> (N p, N p)
    """  #44 (line in Coconut source)
    return (domainLower(x), domainUpper(x))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainBounds)  #41 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def atStart(x: T.Any) -> T.Any:  #48 (line in Coconut source)
    """
    atStart :: EndValues p => p -> Codomain p (N p)
    """  #51 (line in Coconut source)
    if (defines)(x, "__atStart__"):  #52 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__atStart__"))()  #52 (line in Coconut source)
    return _coconut_tail_call_of(atParam)(x, domainLower(x))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atStart)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def atEnd(x: T.Any) -> T.Any:  #55 (line in Coconut source)
    """
    atEnd :: EndValues p => p -> Codomain p (N p)
    """  #58 (line in Coconut source)
    if (defines)(x, "__atEnd__"):  #59 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__atEnd__"))()  #59 (line in Coconut source)
    return _coconut_tail_call_of(atParam)(x, domainUpper(x))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atEnd)  #55 (line in Coconut source)


if TYPE_CHECKING:  #62 (line in Coconut source)
    _coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def splitAtParam(x: _coconut_typevar_P_0, t: float) -> (_coconut.typing.Tuple[_coconut_typevar_P_0, _coconut_typevar_P_0]):  #62 (line in Coconut source)
        """
    splitAtParam :: Sectionable p => p -> N p -> (p, p)
    -- what's before some place, and what's after it
    """  #62 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('0 x, t', {"t": 'float'})  #66 (line in Coconut source)
    def splitAtParam(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)
        """
    splitAtParam :: Sectionable p => p -> N p -> (p, p)
    -- what's before some place, and what's after it
    """  #62 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #62 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_0:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #68 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #68 (line in Coconut source)
                x = _coconut_sentinel  #68 (line in Coconut source)
                t = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #68 (line in Coconut source)
                if (defines)(_coconut_match_temp_0, "__splitAtParam__"):  #68 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #68 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1  #68 (line in Coconut source)
                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                        _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                x = _coconut_match_set_name_x  #68 (line in Coconut source)
                t = _coconut_match_set_name_t  #68 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__splitAtParam__"))(t)  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #69 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #69 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #69 (line in Coconut source)
                x = _coconut_sentinel  #69 (line in Coconut source)
                t = _coconut_sentinel  #69 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #69 (line in Coconut source)
                if (defines)(_coconut_match_temp_2, "__section__"):  #69 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #69 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_3  #69 (line in Coconut source)
                    if not _coconut_match_kwargs:  #69 (line in Coconut source)
                        _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)
                t = _coconut_match_set_name_t  #69 (line in Coconut source)

                return (section(x, domainLower(x), t), section(x, t, domainUpper(x)))  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
                x = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Sectionable", x)  #70 (line in Coconut source)



        if _coconut_match_check_0 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def splitAtParam[P]:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




if TYPE_CHECKING:  #73 (line in Coconut source)
    _coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def section(x: _coconut_typevar_P_1, t1: float, t2: float) -> _coconut_typevar_P_1:  #73 (line in Coconut source)
        """
    section :: Sectionable p => p -> N p -> N p -> p
    -- what's between two places
    """  #73 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('0 x, t1, t2', {"t1": 'float', "t2": 'float'})  #77 (line in Coconut source)
    def section(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    section :: Sectionable p => p -> N p -> N p -> p
    -- what's between two places
    """  #73 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #73 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #73 (line in Coconut source)
        if not _coconut_match_check_1:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_sentinel  #79 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
                t1 = _coconut_sentinel  #79 (line in Coconut source)
                t2 = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #79 (line in Coconut source)
                if (defines)(_coconut_match_temp_4, "__section__"):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #79 (line in Coconut source)
                    _coconut_match_set_name_t1 = _coconut_match_temp_5  #79 (line in Coconut source)
                    _coconut_match_set_name_t2 = _coconut_match_temp_6  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #79 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #79 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__section__"))(t1, t2)  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
                t1 = _coconut_sentinel  #80 (line in Coconut source)
                t2 = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #80 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #80 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_8  #80 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_9  #80 (line in Coconut source)
                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                    _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #80 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #80 (line in Coconut source)
                if t2 == 0:  #80 (line in Coconut source)

                    return _coconut_tail_call_of(reverseDomain)(splitAtParam(x, t1)[0])  #80 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_1 = False  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_sentinel  #81 (line in Coconut source)
                x = _coconut_sentinel  #81 (line in Coconut source)
                t1 = _coconut_sentinel  #81 (line in Coconut source)
                t2 = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("t2" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t1")  #81 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("t2")  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #81 (line in Coconut source)
                _coconut_match_set_name_t1 = _coconut_match_temp_11  #81 (line in Coconut source)
                _coconut_match_set_name_t2 = _coconut_match_temp_12  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                t1 = _coconut_match_set_name_t1  #81 (line in Coconut source)
                t2 = _coconut_match_set_name_t2  #81 (line in Coconut source)

                return splitAtParam(splitAtParam(x, t2)[0], t1 / t2)[1]  #81 (line in Coconut source)



        if _coconut_match_check_1 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def section[P]:', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def reverseDomain(x: _coconut_typevar_P_2) -> _coconut_typevar_P_2:  #84 (line in Coconut source)
    """
    reverseDomain :: Sectionable p => p -> p
    """  #87 (line in Coconut source)
    if (defines)(x, "__reverseDomain__"):  #88 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__reverseDomain__"))()  #88 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Sectionable", x)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverseDomain)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def arcLengthBounded(eps: float, x: T.Any) -> (_coconut.typing.Tuple[float, float]):  #91 (line in Coconut source)
    """
    arcLengthBounded :: HasArcLength p => N p -> p -> Interval (N p)
    -- two lengths, less than eps apart, that the length of x is between
    """  #95 (line in Coconut source)
    if (defines)(x, "__arcLengthBounded__"):  #96 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__arcLengthBounded__"))(eps)  #96 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasArcLength", x)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcLengthBounded)  #91 (line in Coconut source)


def arcLength(eps: float, x: T.Any) -> float:  #99 (line in Coconut source)
    """
    arcLength :: HasArcLength p => N p -> p -> N p
    """  #102 (line in Coconut source)
    lo, hi = arcLengthBounded(eps, x)  #103 (line in Coconut source)
    return (lo + hi) / 2  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcLength)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def stdArcLength(x: T.Any) -> float:  #107 (line in Coconut source)
    """
    stdArcLength :: HasArcLength p => p -> N p
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(arcLength)(stdTolerance, x)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdArcLength)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def arcLengthToParam(eps: float, x: T.Any, length: float) -> float:  #114 (line in Coconut source)
    """
    arcLengthToParam :: HasArcLength p => N p -> p -> N p -> N p
    -- the place that's as far along x as length
    """  #118 (line in Coconut source)
    if (defines)(x, "__arcLengthToParam__"):  #120 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__arcLengthToParam__"))(eps, length)  #120 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasArcLength", x)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcLengthToParam)  #114 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def stdArcLengthToParam(x: T.Any, length: float) -> float:  #125 (line in Coconut source)
    """
    stdArcLengthToParam :: HasArcLength p => p -> N p -> N p
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(arcLengthToParam)(stdTolerance, x, length)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdArcLengthToParam)  #125 (line in Coconut source)


__all__ = [  #132 (line in Coconut source)
    "stdTolerance",  #133 (line in Coconut source)
    "atParam",  #134 (line in Coconut source)
    "domainLower",  #135 (line in Coconut source)
    "domainUpper",  #136 (line in Coconut source)
    "domainBounds",  #137 (line in Coconut source)
    "atStart",  #138 (line in Coconut source)
    "atEnd",  #139 (line in Coconut source)
    "splitAtParam",  #140 (line in Coconut source)
    "section",  #141 (line in Coconut source)
    "reverseDomain",  #142 (line in Coconut source)
    "arcLengthBounded",  #143 (line in Coconut source)
    "arcLength",  #144 (line in Coconut source)
    "stdArcLength",  #145 (line in Coconut source)
    "arcLengthToParam",  #146 (line in Coconut source)
    "stdArcLengthToParam"]  #147 (line in Coconut source)
