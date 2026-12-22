#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6969bc04

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/These/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.These.Combinators: predicates, projections, and rearrangements of
Data.These's These_ (the these package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.Data.Maybe import mapMaybe  #9 (line in Coconut source)
from prelude.Data.These import These_  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.These import This  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.These import That  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.These import These  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.These import justHere  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.These import justThere  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #11 (line in Coconut source)
from prelude.Data.Bifunctor import first  #11 (line in Coconut source)
from prelude.Data.Bifunctor import second  #11 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #15 (line in Coconut source)

@_coconut_tco  #15 (line in Coconut source)
def bimapThese(f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_D_0], t: These_[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> These_[_coconut_typevar_C_0, _coconut_typevar_D_0]:  #15 (line in Coconut source)
    """
    bimapThese :: (a -> c) -> (b -> d) -> These a b -> These c d
    """  #18 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(f, g, t)  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapThese)  #15 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #22 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def mapHere(f: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_C_1], t: These_[_coconut_typevar_A_1, T.Any]) -> These_[_coconut_typevar_C_1, T.Any]:  #22 (line in Coconut source)
    """
    mapHere :: (a -> c) -> These a b -> These c b
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(first)(f, t)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHere)  #22 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def mapThere(g: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_D_1], t: These_[T.Any, _coconut_typevar_B_1]) -> These_[T.Any, _coconut_typevar_D_1]:  #29 (line in Coconut source)
    """
    mapThere :: (b -> d) -> These a b -> These a d
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(second)(g, t)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapThere)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def bitraverseThese(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], t: These_[T.Any, T.Any]) -> T.Any:  #36 (line in Coconut source)
    """
    bitraverseThese :: Applicative f => (a -> f c) -> (b -> f d) -> These a b -> f (These c d)
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, g, t)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverseThese)  #36 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #43 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def swapThese(t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> These_[_coconut_typevar_B_2, _coconut_typevar_A_2]:  #43 (line in Coconut source)
        """
    swapThese :: These a b -> These b a
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> None:  #43 (line in Coconut source)
        if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) or _coconut.isinstance(t, These):  #43 (line in Coconut source)
            pass  #43 (line in Coconut source)
        else:  #43 (line in Coconut source)
            _coconut.match_must_be_total(t)  #43 (line in Coconut source)

else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('1 t')  #46 (line in Coconut source)
    def swapThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    swapThese :: These a b -> These b a
    """  #43 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #43 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if not TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #48 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], This)):  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    x = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, This):  #48 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, This, 'This', 1)  #48 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #48 (line in Coconut source)
                        x = _coconut_match_set_name_x  #48 (line in Coconut source)

            if _coconut_match_check_0:  #48 (line in Coconut source)

                    return _coconut_tail_call_of(That)(x)  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], That)):  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    y = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, That):  #49 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, That, 'That', 1)  #49 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #49 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #49 (line in Coconut source)
                        y = _coconut_match_set_name_y  #49 (line in Coconut source)

            if _coconut_match_check_0:  #49 (line in Coconut source)

                    return _coconut_tail_call_of(This)(y)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], These)):  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    x = _coconut_sentinel  #50 (line in Coconut source)
                    y = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 1:  #50 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, These):  #50 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, These, 'These', 2)  #50 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #50 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #50 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_5[1]  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #50 (line in Coconut source)
                        x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #50 (line in Coconut source)
                        y = _coconut_match_set_name_y  #50 (line in Coconut source)

            if _coconut_match_check_0:  #50 (line in Coconut source)

                    return _coconut_tail_call_of(These)(y, x)  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def swapThese[A, B]:', _coconut_match_args)  #43 (line in Coconut source)




if TYPE_CHECKING:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def assocThese(t: These_[These_[T.Any, T.Any], T.Any]) -> These_[T.Any, These_[T.Any, T.Any]]:  #53 (line in Coconut source)
        """
    assocThese :: These (These a b) c -> These a (These b c)
    """  #53 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #53 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(t: These_[These_[T.Any, T.Any], T.Any]) -> None:  #53 (line in Coconut source)
        if _coconut.isinstance(t, That) or _coconut.isinstance(t, This) and _coconut.isinstance(t, These):  #53 (line in Coconut source)
            pass  #53 (line in Coconut source)
        elif _coconut.isinstance(t, This):  #53 (line in Coconut source)
            _coconut.match_unhandled(t)  #53 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = _coconut.fields_of(This)(t)[0]  #53 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_0, This) or _coconut.isinstance(_coconut_exhaustiveness_field_0, That) or _coconut.isinstance(_coconut_exhaustiveness_field_0, These):  #53 (line in Coconut source)
                pass  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #53 (line in Coconut source)
        elif _coconut.isinstance(t, These):  #53 (line in Coconut source)
            _coconut.match_unhandled(t)  #53 (line in Coconut source)
            _coconut_exhaustiveness_field_1 = _coconut.fields_of(These)(t)[0]  #53 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_1, This) or _coconut.isinstance(_coconut_exhaustiveness_field_1, That) or _coconut.isinstance(_coconut_exhaustiveness_field_1, These):  #53 (line in Coconut source)
                pass  #53 (line in Coconut source)
            else:  #53 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #53 (line in Coconut source)
        else:  #53 (line in Coconut source)
            _coconut.match_must_be_total(t)  #53 (line in Coconut source)

else:  #53 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'These_[These_[T.Any, T.Any], T.Any]', "return": 'These_[T.Any, These_[T.Any, T.Any]]'})  #56 (line in Coconut source)
    def assocThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #53 (line in Coconut source)
        """
    assocThese :: These (These a b) c -> These a (These b c)
    """  #53 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #53 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #53 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #53 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #53 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #53 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #53 (line in Coconut source)
        if not _coconut_match_check_1:  #58 (line in Coconut source)
            if not TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 1)  #58 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], This)) if _coconut_case_fact_1 else False  #58 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_2:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    a = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, This):  #58 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, This, 'This', 1)  #58 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #58 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #58 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_8, This):  #58 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, This, 'This', 1)  #58 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #58 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_9[0]  #58 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                        _coconut_match_check_1 = True  #58 (line in Coconut source)
                if _coconut_match_check_1:  #58 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #58 (line in Coconut source)
                        a = _coconut_match_set_name_a  #58 (line in Coconut source)

            if _coconut_match_check_1:  #58 (line in Coconut source)

                    return _coconut_tail_call_of(This)(a)  #58 (line in Coconut source)

        if not _coconut_match_check_1:  #59 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_2:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                    b = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_args_len == 1:  #59 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, This):  #59 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, This, 'This', 1)  #59 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #59 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_11[0]  #59 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, That):  #59 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, That, 'That', 1)  #59 (line in Coconut source)
                                if _coconut_match_temp_13 is not None:  #59 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_13[0]  #59 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                        _coconut_match_check_1 = True  #59 (line in Coconut source)
                if _coconut_match_check_1:  #59 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #59 (line in Coconut source)
                        b = _coconut_match_set_name_b  #59 (line in Coconut source)

            if _coconut_match_check_1:  #59 (line in Coconut source)

                    return _coconut_tail_call_of(That)(This(b))  #59 (line in Coconut source)

        if not _coconut_match_check_1:  #60 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_2:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #60 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #60 (line in Coconut source)
                if TYPE_CHECKING:  #60 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                    a = _coconut_sentinel  #60 (line in Coconut source)
                    b = _coconut_sentinel  #60 (line in Coconut source)
                if _coconut_match_args_len == 1:  #60 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #60 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, This):  #60 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, This, 'This', 1)  #60 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #60 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_15[0]  #60 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_16, These):  #60 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, These, 'These', 2)  #60 (line in Coconut source)
                                if _coconut_match_temp_17 is not None:  #60 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_17[0]  #60 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_17[1]  #60 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                                        _coconut_match_check_1 = True  #60 (line in Coconut source)
                if _coconut_match_check_1:  #60 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #60 (line in Coconut source)
                        a = _coconut_match_set_name_a  #60 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #60 (line in Coconut source)
                        b = _coconut_match_set_name_b  #60 (line in Coconut source)

            if _coconut_match_check_1:  #60 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, This(b))  #60 (line in Coconut source)

        if not _coconut_match_check_1:  #61 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[0], That)):  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #61 (line in Coconut source)
                if TYPE_CHECKING:  #61 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #61 (line in Coconut source)
                    c = _coconut_sentinel  #61 (line in Coconut source)
                if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #61 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, That):  #61 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, That, 'That', 1)  #61 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #61 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_19[0]  #61 (line in Coconut source)
                            if not _coconut_match_kwargs:  #61 (line in Coconut source)
                                _coconut_match_check_1 = True  #61 (line in Coconut source)
                if _coconut_match_check_1:  #61 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #61 (line in Coconut source)
                        c = _coconut_match_set_name_c  #61 (line in Coconut source)

            if _coconut_match_check_1:  #61 (line in Coconut source)

                    return _coconut_tail_call_of(That)(That(c))  #61 (line in Coconut source)

        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if not TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], These)) if _coconut_case_fact_1 else False  #62 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_3:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #62 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #62 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #62 (line in Coconut source)
                if TYPE_CHECKING:  #62 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
                    a = _coconut_sentinel  #62 (line in Coconut source)
                    c = _coconut_sentinel  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, These):  #62 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, These, 'These', 2)  #62 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #62 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #62 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_21[1]  #62 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_22, This):  #62 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, This, 'This', 1)  #62 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #62 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_23[0]  #62 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                        _coconut_match_check_1 = True  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #62 (line in Coconut source)
                        a = _coconut_match_set_name_a  #62 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #62 (line in Coconut source)
                        c = _coconut_match_set_name_c  #62 (line in Coconut source)

            if _coconut_match_check_1:  #62 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, That(c))  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_3:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #63 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #63 (line in Coconut source)
                if TYPE_CHECKING:  #63 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
                    b = _coconut_sentinel  #63 (line in Coconut source)
                    c = _coconut_sentinel  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, These):  #63 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, These, 'These', 2)  #63 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #63 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #63 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_25[1]  #63 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_26, That):  #63 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, That, 'That', 1)  #63 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #63 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_27[0]  #63 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                        _coconut_match_check_1 = True  #63 (line in Coconut source)
                if _coconut_match_check_1:  #63 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #63 (line in Coconut source)
                        b = _coconut_match_set_name_b  #63 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #63 (line in Coconut source)
                        c = _coconut_match_set_name_c  #63 (line in Coconut source)

            if _coconut_match_check_1:  #63 (line in Coconut source)

                    return _coconut_tail_call_of(That)(These(b, c))  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and _coconut_case_fact_3:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #64 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #64 (line in Coconut source)
                if TYPE_CHECKING:  #64 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                    a = _coconut_sentinel  #64 (line in Coconut source)
                    b = _coconut_sentinel  #64 (line in Coconut source)
                    c = _coconut_sentinel  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, These):  #64 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, These, 'These', 2)  #64 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #64 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #64 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_29[1]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_30, These):  #64 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, These, 'These', 2)  #64 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #64 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_31[0]  #64 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_31[1]  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_1 = True  #64 (line in Coconut source)
                if _coconut_match_check_1:  #64 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #64 (line in Coconut source)
                        a = _coconut_match_set_name_a  #64 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #64 (line in Coconut source)
                        b = _coconut_match_set_name_b  #64 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #64 (line in Coconut source)
                        c = _coconut_match_set_name_c  #64 (line in Coconut source)

            if _coconut_match_check_1:  #64 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, These(b, c))  #64 (line in Coconut source)



        if _coconut_match_check_1 is False:  #53 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assocThese:', _coconut_match_args)  #53 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def unassocThese(t: These_[T.Any, These_[T.Any, T.Any]]) -> These_[These_[T.Any, T.Any], T.Any]:  #67 (line in Coconut source)
        """
    unassocThese :: These a (These b c) -> These (These a b) c
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(t: These_[T.Any, These_[T.Any, T.Any]]) -> None:  #67 (line in Coconut source)
        if _coconut.isinstance(t, This) or _coconut.isinstance(t, That) and _coconut.isinstance(t, These):  #67 (line in Coconut source)
            pass  #67 (line in Coconut source)
        elif _coconut.isinstance(t, That):  #67 (line in Coconut source)
            _coconut.match_unhandled(t)  #67 (line in Coconut source)
            _coconut_exhaustiveness_field_2 = _coconut.fields_of(That)(t)[0]  #67 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_2, This) or _coconut.isinstance(_coconut_exhaustiveness_field_2, That) or _coconut.isinstance(_coconut_exhaustiveness_field_2, These):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #67 (line in Coconut source)
        elif _coconut.isinstance(t, These):  #67 (line in Coconut source)
            _coconut.match_unhandled(t)  #67 (line in Coconut source)
            _coconut_exhaustiveness_field_3 = _coconut.fields_of(These)(t)[1]  #67 (line in Coconut source)
            if _coconut.isinstance(_coconut_exhaustiveness_field_3, This) or _coconut.isinstance(_coconut_exhaustiveness_field_3, That) or _coconut.isinstance(_coconut_exhaustiveness_field_3, These):  #67 (line in Coconut source)
                pass  #67 (line in Coconut source)
            else:  #67 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #67 (line in Coconut source)
        else:  #67 (line in Coconut source)
            _coconut.match_must_be_total(t)  #67 (line in Coconut source)

else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'These_[T.Any, These_[T.Any, T.Any]]', "return": 'These_[These_[T.Any, T.Any], T.Any]'})  #70 (line in Coconut source)
    def unassocThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    unassocThese :: These a (These b c) -> These (These a b) c
    """  #67 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #67 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #67 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_2:  #72 (line in Coconut source)
            if not TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut_match_args_len == 1)  #72 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], This)):  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #72 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #72 (line in Coconut source)
                if TYPE_CHECKING:  #72 (line in Coconut source)
                    a = _coconut_sentinel  #72 (line in Coconut source)
                if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, This):  #72 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, This, 'This', 1)  #72 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_33[0]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_2 = True  #72 (line in Coconut source)
                if _coconut_match_check_2:  #72 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #72 (line in Coconut source)
                        a = _coconut_match_set_name_a  #72 (line in Coconut source)

            if _coconut_match_check_2:  #72 (line in Coconut source)

                    return _coconut_tail_call_of(This)(This(a))  #72 (line in Coconut source)

        if not _coconut_match_check_2:  #73 (line in Coconut source)
            if not TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_fact_5 = (_coconut.isinstance(_coconut_match_args[0], That)) if _coconut_case_fact_4 else False  #73 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_5:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #73 (line in Coconut source)
                if TYPE_CHECKING:  #73 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                    b = _coconut_sentinel  #73 (line in Coconut source)
                if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #73 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, That):  #73 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, That, 'That', 1)  #73 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #73 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_temp_35[0]  #73 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_36, This):  #73 (line in Coconut source)
                                _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, This, 'This', 1)  #73 (line in Coconut source)
                                if _coconut_match_temp_37 is not None:  #73 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_37[0]  #73 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                        _coconut_match_check_2 = True  #73 (line in Coconut source)
                if _coconut_match_check_2:  #73 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #73 (line in Coconut source)
                        b = _coconut_match_set_name_b  #73 (line in Coconut source)

            if _coconut_match_check_2:  #73 (line in Coconut source)

                    return _coconut_tail_call_of(This)(That(b))  #73 (line in Coconut source)

        if not _coconut_match_check_2:  #74 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_5:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #74 (line in Coconut source)
                if TYPE_CHECKING:  #74 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                    c = _coconut_sentinel  #74 (line in Coconut source)
                if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #74 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, That):  #74 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, That, 'That', 1)  #74 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #74 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[0]  #74 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_40, That):  #74 (line in Coconut source)
                                _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, That, 'That', 1)  #74 (line in Coconut source)
                                if _coconut_match_temp_41 is not None:  #74 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_41[0]  #74 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                        _coconut_match_check_2 = True  #74 (line in Coconut source)
                if _coconut_match_check_2:  #74 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #74 (line in Coconut source)
                        c = _coconut_match_set_name_c  #74 (line in Coconut source)

            if _coconut_match_check_2:  #74 (line in Coconut source)

                    return _coconut_tail_call_of(That)(c)  #74 (line in Coconut source)

        if not _coconut_match_check_2:  #75 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_5:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #75 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                    b = _coconut_sentinel  #75 (line in Coconut source)
                    c = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_args_len == 1:  #75 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #75 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, That):  #75 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, That, 'That', 1)  #75 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #75 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43[0]  #75 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_44, These):  #75 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, These, 'These', 2)  #75 (line in Coconut source)
                                if _coconut_match_temp_45 is not None:  #75 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_45[0]  #75 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_45[1]  #75 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                                        _coconut_match_check_2 = True  #75 (line in Coconut source)
                if _coconut_match_check_2:  #75 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #75 (line in Coconut source)
                        b = _coconut_match_set_name_b  #75 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #75 (line in Coconut source)
                        c = _coconut_match_set_name_c  #75 (line in Coconut source)

            if _coconut_match_check_2:  #75 (line in Coconut source)

                    return _coconut_tail_call_of(These)(That(b), c)  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if not TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_fact_6 = (_coconut.isinstance(_coconut_match_args[0], These)) if _coconut_case_fact_4 else False  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_6:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                    a = _coconut_sentinel  #76 (line in Coconut source)
                    b = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, These):  #76 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, These, 'These', 2)  #76 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_47[0]  #76 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[1]  #76 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, This):  #76 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, This, 'This', 1)  #76 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #76 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_49[0]  #76 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                        _coconut_match_check_2 = True  #76 (line in Coconut source)
                if _coconut_match_check_2:  #76 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                        a = _coconut_match_set_name_a  #76 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #76 (line in Coconut source)
                        b = _coconut_match_set_name_b  #76 (line in Coconut source)

            if _coconut_match_check_2:  #76 (line in Coconut source)

                    return _coconut_tail_call_of(This)(These(a, b))  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_6:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #77 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #77 (line in Coconut source)
                if TYPE_CHECKING:  #77 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                    a = _coconut_sentinel  #77 (line in Coconut source)
                    c = _coconut_sentinel  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_50, These):  #77 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, These, 'These', 2)  #77 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_51[0]  #77 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51[1]  #77 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_52, That):  #77 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, That, 'That', 1)  #77 (line in Coconut source)
                                if _coconut_match_temp_53 is not None:  #77 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_53[0]  #77 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                        _coconut_match_check_2 = True  #77 (line in Coconut source)
                if _coconut_match_check_2:  #77 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #77 (line in Coconut source)
                        a = _coconut_match_set_name_a  #77 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #77 (line in Coconut source)
                        c = _coconut_match_set_name_c  #77 (line in Coconut source)

            if _coconut_match_check_2:  #77 (line in Coconut source)

                    return _coconut_tail_call_of(These)(This(a), c)  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and _coconut_case_fact_6:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_sentinel  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                    a = _coconut_sentinel  #78 (line in Coconut source)
                    b = _coconut_sentinel  #78 (line in Coconut source)
                    c = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, These):  #78 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, These, 'These', 2)  #78 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_55[0]  #78 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_temp_55[1]  #78 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_56, These):  #78 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, These, 'These', 2)  #78 (line in Coconut source)
                                if _coconut_match_temp_57 is not None:  #78 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_57[0]  #78 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_57[1]  #78 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                        _coconut_match_check_2 = True  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #78 (line in Coconut source)
                        a = _coconut_match_set_name_a  #78 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #78 (line in Coconut source)
                        b = _coconut_match_set_name_b  #78 (line in Coconut source)
                    if _coconut_match_set_name_c is not _coconut_sentinel:  #78 (line in Coconut source)
                        c = _coconut_match_set_name_c  #78 (line in Coconut source)

            if _coconut_match_check_2:  #78 (line in Coconut source)

                    return _coconut_tail_call_of(These)(These(a, b), c)  #78 (line in Coconut source)


# Projections:



        if _coconut_match_check_2 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unassocThese:', _coconut_match_args)  #67 (line in Coconut source)




if TYPE_CHECKING:  #84 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def justThis(t: These_[_coconut_typevar_A_3, T.Any]) -> Maybe[_coconut_typevar_A_3]:  #84 (line in Coconut source)
        """
    justThis :: These a b -> Maybe a
    -- the value of a This (and Nothing for a These)
    """  #84 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 t')  #88 (line in Coconut source)
    def justThis(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    justThis :: These a b -> Maybe a
    -- the value of a This (and Nothing for a These)
    """  #84 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #84 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #84 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #84 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_3:  #90 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], This)):  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    x = _coconut_sentinel  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, This):  #90 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, This, 'This', 1)  #90 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #90 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_3 = True  #90 (line in Coconut source)
                if _coconut_match_check_3:  #90 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #90 (line in Coconut source)
                        x = _coconut_match_set_name_x  #90 (line in Coconut source)

            if _coconut_match_check_3:  #90 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_3 = True  #91 (line in Coconut source)

            if _coconut_match_check_3:  #91 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #91 (line in Coconut source)



        if _coconut_match_check_3 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThis[A]:', _coconut_match_args)  #84 (line in Coconut source)




if TYPE_CHECKING:  #94 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def justThat(t: These_[T.Any, _coconut_typevar_B_3]) -> Maybe[_coconut_typevar_B_3]:  #94 (line in Coconut source)
        """
    justThat :: These a b -> Maybe b
    -- the value of a That (and Nothing for a These)
    """  #94 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    @_coconut_match_params('1 t')  #98 (line in Coconut source)
    def justThat(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #94 (line in Coconut source)
        """
    justThat :: These a b -> Maybe b
    -- the value of a That (and Nothing for a These)
    """  #94 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #94 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #94 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #94 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #94 (line in Coconut source)
        if TYPE_CHECKING:  #94 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #94 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #94 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #94 (line in Coconut source)
        if not _coconut_match_check_4:  #100 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], That)):  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    y = _coconut_sentinel  #100 (line in Coconut source)
                if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, That):  #100 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, That, 'That', 1)  #100 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_61[0]  #100 (line in Coconut source)
                            if not _coconut_match_kwargs:  #100 (line in Coconut source)
                                _coconut_match_check_4 = True  #100 (line in Coconut source)
                if _coconut_match_check_4:  #100 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #100 (line in Coconut source)
                        y = _coconut_match_set_name_y  #100 (line in Coconut source)

            if _coconut_match_check_4:  #100 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #100 (line in Coconut source)

        if not _coconut_match_check_4:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
            if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_4 = True  #101 (line in Coconut source)

            if _coconut_match_check_4:  #101 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #101 (line in Coconut source)



        if _coconut_match_check_4 is False:  #94 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThat[B]:', _coconut_match_args)  #94 (line in Coconut source)




if TYPE_CHECKING:  #104 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def justThese(t: These_[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_4])]:  #104 (line in Coconut source)
        """
    justThese :: These a b -> Maybe (a, b)
    """  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('1 t')  #107 (line in Coconut source)
    def justThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    justThese :: These a b -> Maybe (a, b)
    """  #104 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #104 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #104 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #104 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_5:  #109 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 1)) and (_coconut.isinstance(_coconut_match_args[0], These)):  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                    y = _coconut_sentinel  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, These):  #109 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, These, 'These', 2)  #109 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_63[0]  #109 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_63[1]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_5 = True  #109 (line in Coconut source)
                if _coconut_match_check_5:  #109 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #109 (line in Coconut source)
                        y = _coconut_match_set_name_y  #109 (line in Coconut source)

            if _coconut_match_check_5:  #109 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((x, y))  #109 (line in Coconut source)

        if not _coconut_match_check_5:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_5 = True  #110 (line in Coconut source)

            if _coconut_match_check_5:  #110 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #110 (line in Coconut source)


# The cat functions are lazy.



        if _coconut_match_check_5 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThese[A, B]:', _coconut_match_args)  #104 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def catThis(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_5, T.Any]]) -> T.Iterator[_coconut_typevar_A_5]:  #116 (line in Coconut source)
    """
    catThis :: [These a b] -> [a]
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThis, ts)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThis)  #116 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def catThat(ts: _coconut.typing.Iterable[These_[T.Any, _coconut_typevar_B_5]]) -> T.Iterator[_coconut_typevar_B_5]:  #123 (line in Coconut source)
    """
    catThat :: [These a b] -> [b]
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThat, ts)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThat)  #123 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def catThese(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_6, _coconut_typevar_B_6]]) -> T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])]:  #130 (line in Coconut source)
    """
    catThese :: [These a b] -> [(a, b)]
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThese, ts)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThese)  #130 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def catHere(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_7, T.Any]]) -> T.Iterator[_coconut_typevar_A_7]:  #137 (line in Coconut source)
    """
    catHere :: [These a b] -> [a]
    -- the values of the Thises and the first values of the Theses
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justHere, ts)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catHere)  #137 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def catThere(ts: _coconut.typing.Iterable[These_[T.Any, _coconut_typevar_B_7]]) -> T.Iterator[_coconut_typevar_B_7]:  #145 (line in Coconut source)
    """
    catThere :: [These a b] -> [b]
    -- the values of the Thats and the second values of the Theses
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThere, ts)  #150 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThere)  #145 (line in Coconut source)


def isThis(t: These_[T.Any, T.Any]) -> bool:  #156 (line in Coconut source)
    """
    isThis :: These a b -> Bool
    """  #159 (line in Coconut source)
    return (isinstance)(t, This)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThis)  #156 (line in Coconut source)


def isThat(t: These_[T.Any, T.Any]) -> bool:  #163 (line in Coconut source)
    """
    isThat :: These a b -> Bool
    """  #166 (line in Coconut source)
    return (isinstance)(t, That)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThat)  #163 (line in Coconut source)


def isThese(t: These_[T.Any, T.Any]) -> bool:  #170 (line in Coconut source)
    """
    isThese :: These a b -> Bool
    """  #173 (line in Coconut source)
    return (isinstance)(t, These)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThese)  #170 (line in Coconut source)


def hasHere(t: These_[T.Any, T.Any]) -> bool:  #177 (line in Coconut source)
    """
    hasHere :: These a b -> Bool
    -- whether t is a This or a These
    """  #181 (line in Coconut source)
    return not (isinstance)(t, That)  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasHere)  #177 (line in Coconut source)


def hasThere(t: These_[T.Any, T.Any]) -> bool:  #185 (line in Coconut source)
    """
    hasThere :: These a b -> Bool
    -- whether t is a That or a These
    """  #189 (line in Coconut source)
    return not (isinstance)(t, This)  #190 (line in Coconut source)


# Maps that keep the constructor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasThere)  #185 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def mapThis(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], t: These_[_coconut_typevar_A_8, T.Any]) -> These_[_coconut_typevar_A_8, T.Any]:  #196 (line in Coconut source)
        """
    mapThis :: (a -> a) -> These a b -> These a b
    -- applies func to the value of a This, and leaves the others alone
    """  #196 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #200 (line in Coconut source)
    def mapThis(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    mapThis :: (a -> a) -> These a b -> These a b
    -- applies func to the value of a This, and leaves the others alone
    """  #196 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #196 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_6:  #202 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], This)):  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #202 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #202 (line in Coconut source)
                if TYPE_CHECKING:  #202 (line in Coconut source)
                    func = _coconut_sentinel  #202 (line in Coconut source)
                    x = _coconut_sentinel  #202 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #202 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #202 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1]  #202 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, This):  #202 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, This, 'This', 1)  #202 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #202 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_65[0]  #202 (line in Coconut source)
                            if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                _coconut_match_check_6 = True  #202 (line in Coconut source)
                if _coconut_match_check_6:  #202 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #202 (line in Coconut source)
                        func = _coconut_match_set_name_func  #202 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #202 (line in Coconut source)
                        x = _coconut_match_set_name_x  #202 (line in Coconut source)

            if _coconut_match_check_6:  #202 (line in Coconut source)

                    return _coconut_tail_call_of(This)(func(x))  #202 (line in Coconut source)

        if not _coconut_match_check_6:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                t = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #203 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_66  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_6 = True  #203 (line in Coconut source)
            if _coconut_match_check_6:  #203 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #203 (line in Coconut source)
                    t = _coconut_match_set_name_t  #203 (line in Coconut source)

            if _coconut_match_check_6:  #203 (line in Coconut source)

                    return t  #203 (line in Coconut source)



        if _coconut_match_check_6 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThis[A]:', _coconut_match_args)  #196 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def mapThat(func: _coconut.typing.Callable[[_coconut_typevar_B_8], _coconut_typevar_B_8], t: These_[T.Any, _coconut_typevar_B_8]) -> These_[T.Any, _coconut_typevar_B_8]:  #206 (line in Coconut source)
        """
    mapThat :: (b -> b) -> These a b -> These a b
    -- applies func to the value of a That, and leaves the others alone
    """  #206 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #206 (line in Coconut source)
else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #210 (line in Coconut source)
    def mapThat(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """
    mapThat :: (b -> b) -> These a b -> These a b
    -- applies func to the value of a That, and leaves the others alone
    """  #206 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #206 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #206 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #206 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_7:  #212 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], That)):  #212 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #212 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #212 (line in Coconut source)
                if TYPE_CHECKING:  #212 (line in Coconut source)
                    func = _coconut_sentinel  #212 (line in Coconut source)
                    y = _coconut_sentinel  #212 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #212 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[1]  #212 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, That):  #212 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, That, 'That', 1)  #212 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #212 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_68[0]  #212 (line in Coconut source)
                            if not _coconut_match_kwargs:  #212 (line in Coconut source)
                                _coconut_match_check_7 = True  #212 (line in Coconut source)
                if _coconut_match_check_7:  #212 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #212 (line in Coconut source)
                        func = _coconut_match_set_name_func  #212 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #212 (line in Coconut source)
                        y = _coconut_match_set_name_y  #212 (line in Coconut source)

            if _coconut_match_check_7:  #212 (line in Coconut source)

                    return _coconut_tail_call_of(That)(func(y))  #212 (line in Coconut source)

        if not _coconut_match_check_7:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                t = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #213 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_69  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_7 = True  #213 (line in Coconut source)
            if _coconut_match_check_7:  #213 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #213 (line in Coconut source)
                    t = _coconut_match_set_name_t  #213 (line in Coconut source)

            if _coconut_match_check_7:  #213 (line in Coconut source)

                    return t  #213 (line in Coconut source)



        if _coconut_match_check_7 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThat[B]:', _coconut_match_args)  #206 (line in Coconut source)




if TYPE_CHECKING:  #216 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #216 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def mapThese(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], (_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], t: These_[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> These_[_coconut_typevar_A_9, _coconut_typevar_B_9]:  #216 (line in Coconut source)
        """
    mapThese :: ((a, b) -> (a, b)) -> These a b -> These a b
    -- applies func to the pair in a These, and leaves the others alone
    """  #216 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #220 (line in Coconut source)
    def mapThese(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """
    mapThese :: ((a, b) -> (a, b)) -> These a b -> These a b
    -- applies func to the pair in a These, and leaves the others alone
    """  #216 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #216 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #216 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #216 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_8:  #222 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 2)) and (_coconut.isinstance(_coconut_match_args[1], These)):  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #222 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #222 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    func = _coconut_sentinel  #222 (line in Coconut source)
                    x = _coconut_sentinel  #222 (line in Coconut source)
                    y = _coconut_sentinel  #222 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #222 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #222 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1]  #222 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_70, These):  #222 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, These, 'These', 2)  #222 (line in Coconut source)
                        if _coconut_match_temp_71 is not None:  #222 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_71[0]  #222 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_71[1]  #222 (line in Coconut source)
                            if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                _coconut_match_check_8 = True  #222 (line in Coconut source)
                if _coconut_match_check_8:  #222 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #222 (line in Coconut source)
                        func = _coconut_match_set_name_func  #222 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #222 (line in Coconut source)
                        x = _coconut_match_set_name_x  #222 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #222 (line in Coconut source)
                        y = _coconut_match_set_name_y  #222 (line in Coconut source)

            if _coconut_match_check_8:  #222 (line in Coconut source)

                    return _coconut_tail_call_of(These)(*func((x, y)))  #222 (line in Coconut source)

        if not _coconut_match_check_8:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                t = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #223 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_72  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_8 = True  #223 (line in Coconut source)
            if _coconut_match_check_8:  #223 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #223 (line in Coconut source)
                    t = _coconut_match_set_name_t  #223 (line in Coconut source)

            if _coconut_match_check_8:  #223 (line in Coconut source)

                    return t  #223 (line in Coconut source)



        if _coconut_match_check_8 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThese[A, B]:', _coconut_match_args)  #216 (line in Coconut source)




__all__ = ["bimapThese", "mapHere", "mapThere", "bitraverseThese", "swapThese", "assocThese", "unassocThese", "justThis", "justThat", "justThese", "justHere", "justThere", "catThis", "catThat", "catThese", "catHere", "catThere", "isThis", "isThat", "isThese", "hasHere", "hasThere", "mapThis", "mapThat", "mapThese"]  #226 (line in Coconut source)
