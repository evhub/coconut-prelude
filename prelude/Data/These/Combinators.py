#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7fc1fac2

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/These/Combinators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.These.Combinators: predicates, projections, and rearrangements of
Data.These's These_ (the these package).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.Data.Maybe import mapMaybe  #9 (line in Coconut source)
from prelude.Data.These import These_  #10 (line in Coconut source)
from prelude.Data.These import This  #10 (line in Coconut source)
from prelude.Data.These import That  #10 (line in Coconut source)
from prelude.Data.These import These  #10 (line in Coconut source)
from prelude.Data.These import justHere  #10 (line in Coconut source)
from prelude.Data.These import justThere  #10 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #11 (line in Coconut source)
from prelude.Data.Bifunctor import first  #11 (line in Coconut source)
from prelude.Data.Bifunctor import second  #11 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #15 (line in Coconut source)

@_coconut_tco  #18 (line in Coconut source)
def bimapThese(f: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0], g: _coconut.typing.Callable[[_coconut_typevar_B_0], _coconut_typevar_D_0], t: These_[_coconut_typevar_A_0, _coconut_typevar_B_0]) -> These_[_coconut_typevar_C_0, _coconut_typevar_D_0]:  #15 (line in Coconut source)
    """
    bimapThese :: (a -> c) -> (b -> d) -> These a b -> These c d
    """  #18 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(f, g, t)  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapThese)  #15 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #22 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def mapHere(f: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_C_1], t: These_[_coconut_typevar_A_1, T.Any]) -> These_[_coconut_typevar_C_1, T.Any]:  #22 (line in Coconut source)
    """
    mapHere :: (a -> c) -> These a b -> These c b
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(first)(f, t)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapHere)  #22 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #29 (line in Coconut source)

@_coconut_tco  #32 (line in Coconut source)
def mapThere(g: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_D_1], t: These_[T.Any, _coconut_typevar_B_1]) -> These_[T.Any, _coconut_typevar_D_1]:  #29 (line in Coconut source)
    """
    mapThere :: (b -> d) -> These a b -> These a d
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(second)(g, t)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapThere)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def bitraverseThese(  #36 (line in Coconut source)
    f: _coconut.typing.Callable[[T.Any], T.Any],  #37 (line in Coconut source)
    g: _coconut.typing.Callable[[T.Any], T.Any],  #38 (line in Coconut source)
    t: These_[T.Any, T.Any]  #39 (line in Coconut source)
    ) -> T.Any:  #40 (line in Coconut source)
    """
    bitraverseThese :: Applicative f => (a -> f c) -> (b -> f d) -> These a b -> f (These c d)
    """  #43 (line in Coconut source)
    return _coconut_tail_call_of(bitraverse)(f, g, t)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverseThese)  #36 (line in Coconut source)


if TYPE_CHECKING:  #47 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #47 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def swapThese(t: These_[_coconut_typevar_A_2, _coconut_typevar_B_2]) -> These_[_coconut_typevar_B_2, _coconut_typevar_A_2]:  #47 (line in Coconut source)
        """
    swapThese :: These a b -> These b a
    """  #47 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #47 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(t, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(t, _coconut.unhandled_data_type(These, 2)[0] or These):  #47 (line in Coconut source)
                pass  #47 (line in Coconut source)
            else:  #47 (line in Coconut source)
                _coconut.match_must_be_total(t)  #47 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        if _coconut.isinstance(t, This):  #52 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #52 (line in Coconut source)
            return That(_coconut_case_x_0)  #52 (line in Coconut source)
        if _coconut.isinstance(t, That):  #53 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #53 (line in Coconut source)
            return This(_coconut_case_y_0)  #53 (line in Coconut source)
        if _coconut.isinstance(t, These):  #54 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #54 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #54 (line in Coconut source)
            return These(_coconut_case_y_1, _coconut_case_x_1)  #54 (line in Coconut source)


        raise _coconut.NotImplementedError  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    @_coconut_match_params('1 t')  #47 (line in Coconut source)
    def swapThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
        """
    swapThese :: These a b -> These b a
    """  #47 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #52 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, This, 'This', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, This, 'This', 1, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                return _coconut_tail_call_of(That)(x)  #52 (line in Coconut source)

        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #53 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, That, 'That', 1)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #53 (line in Coconut source)
                        _coconut_match_check_0 = None  #53 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, That, 'That', 1, ())  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                y = _coconut_match_set_name_y  #53 (line in Coconut source)

                return _coconut_tail_call_of(This)(y)  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #54 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, These, 'These', 2)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_5[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #54 (line in Coconut source)
                        _coconut_match_check_0 = None  #54 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, These, 'These', 2, ())  #54 (line in Coconut source)
            if _coconut_match_check_0:  #54 (line in Coconut source)
                x = _coconut_match_set_name_x  #54 (line in Coconut source)
                y = _coconut_match_set_name_y  #54 (line in Coconut source)

                return _coconut_tail_call_of(These)(y, x)  #54 (line in Coconut source)



        if not _coconut_match_check_0:  #47 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def swapThese[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #47 (line in Coconut source)




if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def assocThese(t: These_[These_[T.Any, T.Any], T.Any]) -> These_[T.Any, These_[T.Any, T.Any]]:  #57 (line in Coconut source)
        """
    assocThese :: These (These a b) c -> These a (These b c)
    """  #57 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #57 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(t, _coconut.unhandled_data_type(This, 1)[0] or This) and _coconut.isinstance(t, _coconut.unhandled_data_type(These, 2)[0] or These):  #57 (line in Coconut source)
                pass  #57 (line in Coconut source)
            elif _coconut.isinstance(t, _coconut.unhandled_data_type(This, 1)[0] or This):  #57 (line in Coconut source)
                _coconut.match_unhandled(t)  #57 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(These, 2)[0] or These):  #57 (line in Coconut source)
                    pass  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #57 (line in Coconut source)
            elif _coconut.isinstance(t, _coconut.unhandled_data_type(These, 2)[0] or These):  #57 (line in Coconut source)
                _coconut.match_unhandled(t)  #57 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(These, 2)[0] or These):  #57 (line in Coconut source)
                    pass  #57 (line in Coconut source)
                else:  #57 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #57 (line in Coconut source)
            else:  #57 (line in Coconut source)
                _coconut.match_must_be_total(t)  #57 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.bool():  #62 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #62 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, This)  #62 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(This)(_coconut_case_item_0))[0]  #62 (line in Coconut source)
            return This(_coconut_case_a_0)  #62 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.bool():  #63 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #63 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, That)  #63 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(That)(_coconut_case_item_1))[0]  #63 (line in Coconut source)
            return That(This(_coconut_case_b_0))  #63 (line in Coconut source)
        if _coconut.isinstance(t, This) and _coconut.bool():  #64 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #64 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, These)  #64 (line in Coconut source)
            _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_2))[0]  #64 (line in Coconut source)
            _coconut_case_b_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_2))[1]  #64 (line in Coconut source)
            return These(_coconut_case_a_1, This(_coconut_case_b_1))  #64 (line in Coconut source)
        if _coconut.isinstance(t, That):  #65 (line in Coconut source)
            _coconut_case_c_0 = _coconut_sentinel  #65 (line in Coconut source)
            return That(That(_coconut_case_c_0))  #65 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #66 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #66 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, This)  #66 (line in Coconut source)
            _coconut_case_a_2 = _coconut.data_fields_tuple(_coconut.fields_of(This)(_coconut_case_item_3))[0]  #66 (line in Coconut source)
            _coconut_case_c_1 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #66 (line in Coconut source)
            return These(_coconut_case_a_2, That(_coconut_case_c_1))  #66 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #67 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #67 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, That)  #67 (line in Coconut source)
            _coconut_case_b_2 = _coconut.data_fields_tuple(_coconut.fields_of(That)(_coconut_case_item_4))[0]  #67 (line in Coconut source)
            _coconut_case_c_2 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #67 (line in Coconut source)
            return That(These(_coconut_case_b_2, _coconut_case_c_2))  #67 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #68 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #68 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, These)  #68 (line in Coconut source)
            _coconut_case_a_3 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_5))[0]  #68 (line in Coconut source)
            _coconut_case_b_3 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_5))[1]  #68 (line in Coconut source)
            _coconut_case_c_3 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #68 (line in Coconut source)
            return These(_coconut_case_a_3, These(_coconut_case_b_3, _coconut_case_c_3))  #68 (line in Coconut source)


        raise _coconut.NotImplementedError  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'These_[These_[T.Any, T.Any], T.Any]', "return": 'These_[T.Any, These_[T.Any, T.Any]]'})  #57 (line in Coconut source)
    def assocThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    assocThese :: These (These a b) c -> These a (These b c)
    """  #57 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        if not TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_temp_7 = _coconut_match_temp_8 = _coconut_match_temp_9 = _coconut_match_temp_10 = _coconut_sentinel  #57 (line in Coconut source)
        if not _coconut_match_check_1:  #62 (line in Coconut source)
            if not TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This))) if _coconut_match_args_len == 1 else False  #62 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #62 (line in Coconut source)
                if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #62 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This))):  #62 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_11, This, 'This', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #62 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_6[0]  #62 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_12, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #62 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_12, This, 'This', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #62 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_7[0]  #62 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #62 (line in Coconut source)
                                        _coconut_match_check_1 = True  #62 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #62 (line in Coconut source)
                                    _coconut_match_check_1 = None  #62 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_12, This, 'This', 1, ())  #62 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #62 (line in Coconut source)
                            _coconut_match_check_1 = None  #62 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_11, This, 'This', 1, ())  #62 (line in Coconut source)
                if _coconut_match_check_1:  #62 (line in Coconut source)
                    a = _coconut_match_set_name_a  #62 (line in Coconut source)

                    return _coconut_tail_call_of(This)(a)  #62 (line in Coconut source)

        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #63 (line in Coconut source)
                if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #63 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This))):  #63 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, This, 'This', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #63 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #63 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[0]  #63 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_15, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #63 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_15, That, 'That', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                                if _coconut_match_temp_9 is not None:  #63 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_9[0]  #63 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                        _coconut_match_check_1 = True  #63 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #63 (line in Coconut source)
                                    _coconut_match_check_1 = None  #63 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_15, That, 'That', 1, ())  #63 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #63 (line in Coconut source)
                            _coconut_match_check_1 = None  #63 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, This, 'This', 1, ())  #63 (line in Coconut source)
                if _coconut_match_check_1:  #63 (line in Coconut source)
                    b = _coconut_match_set_name_b  #63 (line in Coconut source)

                    return _coconut_tail_call_of(That)(This(b))  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This))):  #64 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, This, 'This', 1) if TYPE_CHECKING or _coconut_match_temp_6 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #64 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #64 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #64 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_18, These, 'These', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #64 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_10[0]  #64 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_10[1]  #64 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                        _coconut_match_check_1 = True  #64 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #64 (line in Coconut source)
                                    _coconut_match_check_1 = None  #64 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_18, These, 'These', 2, ())  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #64 (line in Coconut source)
                            _coconut_match_check_1 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_16, This, 'This', 1, ())  #64 (line in Coconut source)
                if _coconut_match_check_1:  #64 (line in Coconut source)
                    a = _coconut_match_set_name_a  #64 (line in Coconut source)
                    b = _coconut_match_set_name_b  #64 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, This(b))  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #65 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, That, 'That', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #65 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_20[0]  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #65 (line in Coconut source)
                        _coconut_match_check_1 = None  #65 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, That, 'That', 1, ())  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                c = _coconut_match_set_name_c  #65 (line in Coconut source)

                return _coconut_tail_call_of(That)(That(c))  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if not TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))) if _coconut_match_args_len == 1 else False  #66 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #66 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_21, These, 'These', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #66 (line in Coconut source)
                            _coconut_match_temp_22 = _coconut_match_temp_8[0]  #66 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_8[1]  #66 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_7 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This))):  #66 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, This, 'This', 1) if TYPE_CHECKING or _coconut_match_temp_7 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #66 (line in Coconut source)
                                if _coconut_match_temp_23 is not None:  #66 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_23[0]  #66 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                        _coconut_match_check_1 = True  #66 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #66 (line in Coconut source)
                                    _coconut_match_check_1 = None  #66 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_22, This, 'This', 1, ())  #66 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #66 (line in Coconut source)
                            _coconut_match_check_1 = None  #66 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_21, These, 'These', 2, ())  #66 (line in Coconut source)
                if _coconut_match_check_1:  #66 (line in Coconut source)
                    a = _coconut_match_set_name_a  #66 (line in Coconut source)
                    c = _coconut_match_set_name_c  #66 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, That(c))  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #67 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, These, 'These', 2) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_24 else _coconut_match_temp_24  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #67 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25[0]  #67 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_25[1]  #67 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_9 is _coconut_match_temp_26 or _coconut.isinstance(_coconut_match_temp_26, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That))):  #67 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, That, 'That', 1) if TYPE_CHECKING or _coconut_match_temp_9 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #67 (line in Coconut source)
                                if _coconut_match_temp_27 is not None:  #67 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_27[0]  #67 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                        _coconut_match_check_1 = True  #67 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #67 (line in Coconut source)
                                    _coconut_match_check_1 = None  #67 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_26, That, 'That', 1, ())  #67 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #67 (line in Coconut source)
                            _coconut_match_check_1 = None  #67 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_24, These, 'These', 2, ())  #67 (line in Coconut source)
                if _coconut_match_check_1:  #67 (line in Coconut source)
                    b = _coconut_match_set_name_b  #67 (line in Coconut source)
                    c = _coconut_match_set_name_c  #67 (line in Coconut source)

                    return _coconut_tail_call_of(That)(These(b, c))  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #68 (line in Coconut source)
                if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #68 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #68 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, These, 'These', 2) if TYPE_CHECKING or _coconut_match_temp_8 is not _coconut_match_temp_28 else _coconut_match_temp_28  # type: _coconut_matched_fields  #68 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #68 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29[0]  #68 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_29[1]  #68 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_10 is _coconut_match_temp_30 or _coconut.isinstance(_coconut_match_temp_30, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #68 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, These, 'These', 2) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_30 else _coconut_match_temp_30  # type: _coconut_matched_fields  #68 (line in Coconut source)
                                if _coconut_match_temp_31 is not None:  #68 (line in Coconut source)
                                    _coconut_match_set_name_a = _coconut_match_temp_31[0]  #68 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_31[1]  #68 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                        _coconut_match_check_1 = True  #68 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #68 (line in Coconut source)
                                    _coconut_match_check_1 = None  #68 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_30, These, 'These', 2, ())  #68 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #68 (line in Coconut source)
                            _coconut_match_check_1 = None  #68 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_28, These, 'These', 2, ())  #68 (line in Coconut source)
                if _coconut_match_check_1:  #68 (line in Coconut source)
                    a = _coconut_match_set_name_a  #68 (line in Coconut source)
                    b = _coconut_match_set_name_b  #68 (line in Coconut source)
                    c = _coconut_match_set_name_c  #68 (line in Coconut source)

                    return _coconut_tail_call_of(These)(a, These(b, c))  #68 (line in Coconut source)



        if not _coconut_match_check_1:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def assocThese', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #57 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def unassocThese(t: These_[T.Any, These_[T.Any, T.Any]]) -> These_[These_[T.Any, T.Any], T.Any]:  #71 (line in Coconut source)
        """
    unassocThese :: These a (These b c) -> These (These a b) c
    """  #71 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #71 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(t, _coconut.unhandled_data_type(That, 1)[0] or That) and _coconut.isinstance(t, _coconut.unhandled_data_type(These, 2)[0] or These):  #71 (line in Coconut source)
                pass  #71 (line in Coconut source)
            elif _coconut.isinstance(t, _coconut.unhandled_data_type(That, 1)[0] or That):  #71 (line in Coconut source)
                _coconut.match_unhandled(t)  #71 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(These, 2)[0] or These):  #71 (line in Coconut source)
                    pass  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #71 (line in Coconut source)
            elif _coconut.isinstance(t, _coconut.unhandled_data_type(These, 2)[0] or These):  #71 (line in Coconut source)
                _coconut.match_unhandled(t)  #71 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(These, 2)[0] or These):  #71 (line in Coconut source)
                    pass  #71 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                _coconut.match_must_be_total(t)  #71 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut.isinstance(t, This):  #76 (line in Coconut source)
            _coconut_case_a_4 = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #76 (line in Coconut source)
            return This(This(_coconut_case_a_4))  #76 (line in Coconut source)
        if _coconut.isinstance(t, That) and _coconut.bool():  #77 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #77 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, This)  #77 (line in Coconut source)
            _coconut_case_b_4 = _coconut.data_fields_tuple(_coconut.fields_of(This)(_coconut_case_item_6))[0]  #77 (line in Coconut source)
            return This(That(_coconut_case_b_4))  #77 (line in Coconut source)
        if _coconut.isinstance(t, That) and _coconut.bool():  #78 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #78 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, That)  #78 (line in Coconut source)
            _coconut_case_c_4 = _coconut.data_fields_tuple(_coconut.fields_of(That)(_coconut_case_item_7))[0]  #78 (line in Coconut source)
            return That(_coconut_case_c_4)  #78 (line in Coconut source)
        if _coconut.isinstance(t, That) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, These)  #79 (line in Coconut source)
            _coconut_case_b_5 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_8))[0]  #79 (line in Coconut source)
            _coconut_case_c_5 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_8))[1]  #79 (line in Coconut source)
            return These(That(_coconut_case_b_5), _coconut_case_c_5)  #79 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_a_5 = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, This)  #80 (line in Coconut source)
            _coconut_case_b_6 = _coconut.data_fields_tuple(_coconut.fields_of(This)(_coconut_case_item_9))[0]  #80 (line in Coconut source)
            return This(These(_coconut_case_a_5, _coconut_case_b_6))  #80 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_a_6 = _coconut_sentinel  #81 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, That)  #81 (line in Coconut source)
            _coconut_case_c_6 = _coconut.data_fields_tuple(_coconut.fields_of(That)(_coconut_case_item_10))[0]  #81 (line in Coconut source)
            return These(This(_coconut_case_a_6), _coconut_case_c_6)  #81 (line in Coconut source)
        if _coconut.isinstance(t, These) and _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_a_7 = _coconut_sentinel  #82 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #82 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, These)  #82 (line in Coconut source)
            _coconut_case_b_7 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_11))[0]  #82 (line in Coconut source)
            _coconut_case_c_7 = _coconut.data_fields_tuple(_coconut.fields_of(These)(_coconut_case_item_11))[1]  #82 (line in Coconut source)
            return These(These(_coconut_case_a_7, _coconut_case_b_7), _coconut_case_c_7)  #82 (line in Coconut source)


        # Projections:


        raise _coconut.NotImplementedError  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'These_[T.Any, These_[T.Any, T.Any]]', "return": 'These_[These_[T.Any, T.Any], T.Any]'})  #71 (line in Coconut source)
    def unassocThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    unassocThese :: These a (These b c) -> These (These a b) c
    """  #71 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        if not TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_temp_33 = _coconut_sentinel  #71 (line in Coconut source)
        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #76 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, This, 'This', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_35[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_2 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #76 (line in Coconut source)
                        _coconut_match_check_2 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_34, This, 'This', 1, ())  #76 (line in Coconut source)
            if _coconut_match_check_2:  #76 (line in Coconut source)
                a = _coconut_match_set_name_a  #76 (line in Coconut source)

                return _coconut_tail_call_of(This)(This(a))  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            if not TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That))) if _coconut_match_args_len == 1 else False  #77 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That))):  #77 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_36, That, 'That', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #77 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_32[0]  #77 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_37, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #77 (line in Coconut source)
                                _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, This, 'This', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                                if _coconut_match_temp_38 is not None:  #77 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_38[0]  #77 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                        _coconut_match_check_2 = True  #77 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #77 (line in Coconut source)
                                    _coconut_match_check_2 = None  #77 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_37, This, 'This', 1, ())  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #77 (line in Coconut source)
                            _coconut_match_check_2 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_36, That, 'That', 1, ())  #77 (line in Coconut source)
                if _coconut_match_check_2:  #77 (line in Coconut source)
                    b = _coconut_match_set_name_b  #77 (line in Coconut source)

                    return _coconut_tail_call_of(This)(That(b))  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That))):  #78 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, That, 'That', 1) if TYPE_CHECKING or _coconut_match_temp_32 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #78 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #78 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_40[0]  #78 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_41, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #78 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, That, 'That', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
                                if _coconut_match_temp_42 is not None:  #78 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_42[0]  #78 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                        _coconut_match_check_2 = True  #78 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #78 (line in Coconut source)
                                    _coconut_match_check_2 = None  #78 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_41, That, 'That', 1, ())  #78 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #78 (line in Coconut source)
                            _coconut_match_check_2 = None  #78 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_39, That, 'That', 1, ())  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    c = _coconut_match_set_name_c  #78 (line in Coconut source)

                    return _coconut_tail_call_of(That)(c)  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_43, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That))):  #79 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, That, 'That', 1) if TYPE_CHECKING or _coconut_match_temp_32 is not _coconut_match_temp_43 else _coconut_match_temp_43  # type: _coconut_matched_fields  #79 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #79 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut_match_temp_44[0]  #79 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_45, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #79 (line in Coconut source)
                                _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, These, 'These', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                                if _coconut_match_temp_46 is not None:  #79 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_46[0]  #79 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_46[1]  #79 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                        _coconut_match_check_2 = True  #79 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #79 (line in Coconut source)
                                    _coconut_match_check_2 = None  #79 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_45, These, 'These', 2, ())  #79 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_44 is None:  #79 (line in Coconut source)
                            _coconut_match_check_2 = None  #79 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_43, That, 'That', 1, ())  #79 (line in Coconut source)
                if _coconut_match_check_2:  #79 (line in Coconut source)
                    b = _coconut_match_set_name_b  #79 (line in Coconut source)
                    c = _coconut_match_set_name_c  #79 (line in Coconut source)

                    return _coconut_tail_call_of(These)(That(b), c)  #79 (line in Coconut source)

        if not _coconut_match_check_2:  #80 (line in Coconut source)
            if not TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))) if _coconut_match_args_len == 1 else False  #80 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_47, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #80 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_47, These, 'These', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #80 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_33[0]  #80 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_33[1]  #80 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_48, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #80 (line in Coconut source)
                                _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, This, 'This', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                                if _coconut_match_temp_49 is not None:  #80 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_49[0]  #80 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                        _coconut_match_check_2 = True  #80 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #80 (line in Coconut source)
                                    _coconut_match_check_2 = None  #80 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_48, This, 'This', 1, ())  #80 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #80 (line in Coconut source)
                            _coconut_match_check_2 = None  #80 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_47, These, 'These', 2, ())  #80 (line in Coconut source)
                if _coconut_match_check_2:  #80 (line in Coconut source)
                    a = _coconut_match_set_name_a  #80 (line in Coconut source)
                    b = _coconut_match_set_name_b  #80 (line in Coconut source)

                    return _coconut_tail_call_of(This)(These(a, b))  #80 (line in Coconut source)

        if not _coconut_match_check_2:  #81 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #81 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, These, 'These', 2) if TYPE_CHECKING or _coconut_match_temp_33 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_51[0]  #81 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51[1]  #81 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_52, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #81 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, That, 'That', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                                if _coconut_match_temp_53 is not None:  #81 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_53[0]  #81 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                        _coconut_match_check_2 = True  #81 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #81 (line in Coconut source)
                                    _coconut_match_check_2 = None  #81 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_52, That, 'That', 1, ())  #81 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #81 (line in Coconut source)
                            _coconut_match_check_2 = None  #81 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_50, These, 'These', 2, ())  #81 (line in Coconut source)
                if _coconut_match_check_2:  #81 (line in Coconut source)
                    a = _coconut_match_set_name_a  #81 (line in Coconut source)
                    c = _coconut_match_set_name_c  #81 (line in Coconut source)

                    return _coconut_tail_call_of(These)(This(a), c)  #81 (line in Coconut source)

        if not _coconut_match_check_2:  #82 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #82 (line in Coconut source)
                if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_54, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These))):  #82 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, These, 'These', 2) if TYPE_CHECKING or _coconut_match_temp_33 is not _coconut_match_temp_54 else _coconut_match_temp_54  # type: _coconut_matched_fields  #82 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_55[0]  #82 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_temp_55[1]  #82 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_56, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #82 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, These, 'These', 2)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                                if _coconut_match_temp_57 is not None:  #82 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_57[0]  #82 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_57[1]  #82 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                        _coconut_match_check_2 = True  #82 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #82 (line in Coconut source)
                                    _coconut_match_check_2 = None  #82 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_56, These, 'These', 2, ())  #82 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #82 (line in Coconut source)
                            _coconut_match_check_2 = None  #82 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_54, These, 'These', 2, ())  #82 (line in Coconut source)
                if _coconut_match_check_2:  #82 (line in Coconut source)
                    a = _coconut_match_set_name_a  #82 (line in Coconut source)
                    b = _coconut_match_set_name_b  #82 (line in Coconut source)
                    c = _coconut_match_set_name_c  #82 (line in Coconut source)

                    return _coconut_tail_call_of(These)(These(a, b), c)  #82 (line in Coconut source)






        if not _coconut_match_check_2:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unassocThese', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #71 (line in Coconut source)




if TYPE_CHECKING:  #88 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def justThis(t: These_[_coconut_typevar_A_3, T.Any]) -> Maybe[_coconut_typevar_A_3]:  #88 (line in Coconut source)
        """
    justThis :: These a b -> Maybe a
    -- the value of a This (and Nothing for a These)
    """  #88 (line in Coconut source)

        _coconut_case_fields_25 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(t, This):  #94 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #94 (line in Coconut source)
            return Just(x)  #94 (line in Coconut source)
        return Nothing()  #95 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('1 t')  #88 (line in Coconut source)
    def justThis(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    justThis :: These a b -> Maybe a
    -- the value of a This (and Nothing for a These)
    """  #88 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_3:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #94 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, This, 'This', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_3 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #94 (line in Coconut source)
                        _coconut_match_check_3 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_58, This, 'This', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_3:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #94 (line in Coconut source)

        if not _coconut_match_check_3:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_3 = True  #95 (line in Coconut source)
            if _coconut_match_check_3:  #95 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #95 (line in Coconut source)



        if not _coconut_match_check_3:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThis[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #88 (line in Coconut source)




if TYPE_CHECKING:  #98 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def justThat(t: These_[T.Any, _coconut_typevar_B_3]) -> Maybe[_coconut_typevar_B_3]:  #98 (line in Coconut source)
        """
    justThat :: These a b -> Maybe b
    -- the value of a That (and Nothing for a These)
    """  #98 (line in Coconut source)

        _coconut_case_fields_26 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        if _coconut.isinstance(t, That):  #104 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #104 (line in Coconut source)
            return Just(y)  #104 (line in Coconut source)
        return Nothing()  #105 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 t')  #98 (line in Coconut source)
    def justThat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)
        """
    justThat :: These a b -> Maybe b
    -- the value of a That (and Nothing for a These)
    """  #98 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_4:  #104 (line in Coconut source)
            if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #104 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, That, 'That', 1)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_61[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_4 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #104 (line in Coconut source)
                        _coconut_match_check_4 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_60, That, 'That', 1, ())  #104 (line in Coconut source)
            if _coconut_match_check_4:  #104 (line in Coconut source)
                y = _coconut_match_set_name_y  #104 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y)  #104 (line in Coconut source)

        if not _coconut_match_check_4:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_4 = True  #105 (line in Coconut source)
            if _coconut_match_check_4:  #105 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #105 (line in Coconut source)



        if not _coconut_match_check_4:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThat[B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #98 (line in Coconut source)




if TYPE_CHECKING:  #108 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #108 (line in Coconut source)
    _coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def justThese(t: These_[_coconut_typevar_A_4, _coconut_typevar_B_4]) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_4])]:  #108 (line in Coconut source)
        """
    justThese :: These a b -> Maybe (a, b)
    """  #108 (line in Coconut source)

        _coconut_case_fields_27 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        if _coconut.isinstance(t, These):  #113 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #113 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #113 (line in Coconut source)
            return Just((x, y))  #113 (line in Coconut source)
        return Nothing()  #114 (line in Coconut source)


# The cat functions are lazy.


else:  #108 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    @_coconut_match_params('1 t')  #108 (line in Coconut source)
    def justThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    justThese :: These a b -> Maybe (a, b)
    """  #108 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        if not _coconut_match_check_5:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #113 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, These, 'These', 2)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_63[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_63[1]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_5 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #113 (line in Coconut source)
                        _coconut_match_check_5 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_62, These, 'These', 2, ())  #113 (line in Coconut source)
            if _coconut_match_check_5:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)
                y = _coconut_match_set_name_y  #113 (line in Coconut source)

                return _coconut_tail_call_of(Just)((x, y))  #113 (line in Coconut source)

        if not _coconut_match_check_5:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_5 = True  #114 (line in Coconut source)
            if _coconut_match_check_5:  #114 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #114 (line in Coconut source)






        if not _coconut_match_check_5:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def justThese[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #108 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def catThis(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_5, T.Any]]) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #120 (line in Coconut source)
    """
    catThis :: [These a b] -> [a]
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThis, ts)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThis)  #120 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def catThat(ts: _coconut.typing.Iterable[These_[T.Any, _coconut_typevar_B_5]]) -> _coconut.typing.Iterable[_coconut_typevar_B_5]:  #127 (line in Coconut source)
    """
    catThat :: [These a b] -> [b]
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThat, ts)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThat)  #127 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def catThese(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_6, _coconut_typevar_B_6]]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_6])]:  #134 (line in Coconut source)
    """
    catThese :: [These a b] -> [(a, b)]
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThese, ts)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThese)  #134 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def catHere(ts: _coconut.typing.Iterable[These_[_coconut_typevar_A_7, T.Any]]) -> _coconut.typing.Iterable[_coconut_typevar_A_7]:  #141 (line in Coconut source)
    """
    catHere :: [These a b] -> [a]
    -- the values of the Thises and the first values of the Theses
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justHere, ts)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catHere)  #141 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def catThere(ts: _coconut.typing.Iterable[These_[T.Any, _coconut_typevar_B_7]]) -> _coconut.typing.Iterable[_coconut_typevar_B_7]:  #149 (line in Coconut source)
    """
    catThere :: [These a b] -> [b]
    -- the values of the Thats and the second values of the Theses
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(justThere, ts)  #154 (line in Coconut source)


# Predicates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catThere)  #149 (line in Coconut source)


def isThis(t: These_[T.Any, T.Any]) -> bool:  #160 (line in Coconut source)
    """
    isThis :: These a b -> Bool
    """  #163 (line in Coconut source)
    return (isinstance)(t, This)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThis)  #160 (line in Coconut source)


def isThat(t: These_[T.Any, T.Any]) -> bool:  #167 (line in Coconut source)
    """
    isThat :: These a b -> Bool
    """  #170 (line in Coconut source)
    return (isinstance)(t, That)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThat)  #167 (line in Coconut source)


def isThese(t: These_[T.Any, T.Any]) -> bool:  #174 (line in Coconut source)
    """
    isThese :: These a b -> Bool
    """  #177 (line in Coconut source)
    return (isinstance)(t, These)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isThese)  #174 (line in Coconut source)


def hasHere(t: These_[T.Any, T.Any]) -> bool:  #181 (line in Coconut source)
    """
    hasHere :: These a b -> Bool
    -- whether t is a This or a These
    """  #185 (line in Coconut source)
    return not (isinstance)(t, That)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasHere)  #181 (line in Coconut source)


def hasThere(t: These_[T.Any, T.Any]) -> bool:  #189 (line in Coconut source)
    """
    hasThere :: These a b -> Bool
    -- whether t is a That or a These
    """  #193 (line in Coconut source)
    return not (isinstance)(t, This)  #194 (line in Coconut source)


# Maps that keep the constructor:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasThere)  #189 (line in Coconut source)


if TYPE_CHECKING:  #200 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def mapThis(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_A_8], t: These_[_coconut_typevar_A_8, T.Any]) -> These_[_coconut_typevar_A_8, T.Any]:  #200 (line in Coconut source)
        """
    mapThis :: (a -> a) -> These a b -> These a b
    -- applies func to the value of a This, and leaves the others alone
    """  #200 (line in Coconut source)

        _coconut_case_fields_28 = _coconut_match_fields(None, This, 'This', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut.isinstance(t, This):  #206 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(This)(t))[0]  #206 (line in Coconut source)
            return This(func(x))  #206 (line in Coconut source)
        return t  #207 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #200 (line in Coconut source)
    def mapThis(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """
    mapThis :: (a -> a) -> These a b -> These a b
    -- applies func to the value of a This, and leaves the others alone
    """  #200 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_6:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #206 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #206 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, This, 'This', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_6 = True  #206 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #206 (line in Coconut source)
                        _coconut_match_check_6 = None  #206 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_64, This, 'This', 1, ())  #206 (line in Coconut source)
            if _coconut_match_check_6:  #206 (line in Coconut source)
                func = _coconut_match_set_name_func  #206 (line in Coconut source)
                x = _coconut_match_set_name_x  #206 (line in Coconut source)

                return _coconut_tail_call_of(This)(func(x))  #206 (line in Coconut source)

        if not _coconut_match_check_6:  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #207 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_66  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_6 = True  #207 (line in Coconut source)
            if _coconut_match_check_6:  #207 (line in Coconut source)
                t = _coconut_match_set_name_t  #207 (line in Coconut source)

                return t  #207 (line in Coconut source)



        if not _coconut_match_check_6:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThis[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #200 (line in Coconut source)




if TYPE_CHECKING:  #210 (line in Coconut source)
    _coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def mapThat(func: _coconut.typing.Callable[[_coconut_typevar_B_8], _coconut_typevar_B_8], t: These_[T.Any, _coconut_typevar_B_8]) -> These_[T.Any, _coconut_typevar_B_8]:  #210 (line in Coconut source)
        """
    mapThat :: (b -> b) -> These a b -> These a b
    -- applies func to the value of a That, and leaves the others alone
    """  #210 (line in Coconut source)

        _coconut_case_fields_29 = _coconut_match_fields(None, That, 'That', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut.isinstance(t, That):  #216 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(That)(t))[0]  #216 (line in Coconut source)
            return That(func(y))  #216 (line in Coconut source)
        return t  #217 (line in Coconut source)


else:  #210 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #210 (line in Coconut source)
    def mapThat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #210 (line in Coconut source)
        """
    mapThat :: (b -> b) -> These a b -> These a b
    -- applies func to the value of a That, and leaves the others alone
    """  #210 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #210 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #210 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #210 (line in Coconut source)
        if not _coconut_match_check_7:  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #216 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, That, 'That', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #216 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_68[0]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_7 = True  #216 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #216 (line in Coconut source)
                        _coconut_match_check_7 = None  #216 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_67, That, 'That', 1, ())  #216 (line in Coconut source)
            if _coconut_match_check_7:  #216 (line in Coconut source)
                func = _coconut_match_set_name_func  #216 (line in Coconut source)
                y = _coconut_match_set_name_y  #216 (line in Coconut source)

                return _coconut_tail_call_of(That)(func(y))  #216 (line in Coconut source)

        if not _coconut_match_check_7:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #217 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_69  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_7 = True  #217 (line in Coconut source)
            if _coconut_match_check_7:  #217 (line in Coconut source)
                t = _coconut_match_set_name_t  #217 (line in Coconut source)

                return t  #217 (line in Coconut source)



        if not _coconut_match_check_7:  #210 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThat[B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #210 (line in Coconut source)




if TYPE_CHECKING:  #220 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #220 (line in Coconut source)
    _coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def mapThese(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], (_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_9])], t: These_[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> These_[_coconut_typevar_A_9, _coconut_typevar_B_9]:  #220 (line in Coconut source)
        """
    mapThese :: ((a, b) -> (a, b)) -> These a b -> These a b
    -- applies func to the pair in a These, and leaves the others alone
    """  #220 (line in Coconut source)

        _coconut_case_fields_30 = _coconut_match_fields(None, These, 'These', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        if _coconut.isinstance(t, These):  #226 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[0]  #226 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(These)(t))[1]  #226 (line in Coconut source)
            return These(*func((x, y)))  #226 (line in Coconut source)
        return t  #227 (line in Coconut source)


else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('0 func, t')  #220 (line in Coconut source)
    def mapThese(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """
    mapThese :: ((a, b) -> (a, b)) -> These a b -> These a b
    -- applies func to the pair in a These, and leaves the others alone
    """  #220 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        if not _coconut_match_check_8:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #226 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #226 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, These, 'These', 2)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #226 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_71[1]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_8 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #226 (line in Coconut source)
                        _coconut_match_check_8 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_70, These, 'These', 2, ())  #226 (line in Coconut source)
            if _coconut_match_check_8:  #226 (line in Coconut source)
                func = _coconut_match_set_name_func  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)
                y = _coconut_match_set_name_y  #226 (line in Coconut source)

                return _coconut_tail_call_of(These)(*func((x, y)))  #226 (line in Coconut source)

        if not _coconut_match_check_8:  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #227 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_72  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_8 = True  #227 (line in Coconut source)
            if _coconut_match_check_8:  #227 (line in Coconut source)
                t = _coconut_match_set_name_t  #227 (line in Coconut source)

                return t  #227 (line in Coconut source)



        if not _coconut_match_check_8:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapThese[A, B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #220 (line in Coconut source)




__all__ = [  #230 (line in Coconut source)
    "bimapThese",  #231 (line in Coconut source)
    "mapHere",  #232 (line in Coconut source)
    "mapThere",  #233 (line in Coconut source)
    "bitraverseThese",  #234 (line in Coconut source)
    "swapThese",  #235 (line in Coconut source)
    "assocThese",  #236 (line in Coconut source)
    "unassocThese",  #237 (line in Coconut source)
    "justThis",  #238 (line in Coconut source)
    "justThat",  #239 (line in Coconut source)
    "justThese",  #240 (line in Coconut source)
    "justHere",  #241 (line in Coconut source)
    "justThere",  #242 (line in Coconut source)
    "catThis",  #243 (line in Coconut source)
    "catThat",  #244 (line in Coconut source)
    "catThese",  #245 (line in Coconut source)
    "catHere",  #246 (line in Coconut source)
    "catThere",  #247 (line in Coconut source)
    "isThis",  #248 (line in Coconut source)
    "isThat",  #249 (line in Coconut source)
    "isThese",  #250 (line in Coconut source)
    "hasHere",  #251 (line in Coconut source)
    "hasThere",  #252 (line in Coconut source)
    "mapThis",  #253 (line in Coconut source)
    "mapThat",  #254 (line in Coconut source)
    "mapThese"]  #255 (line in Coconut source)
