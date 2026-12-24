#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6c24ec20

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Data/Profunctor/Choice.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Choice (the profunctors package): profunctors that let
something else go by instead, and the cofree and free ones.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Control.Category import andThen  #10 (line in Coconut source)
from prelude.Data.Profunctor import dimap  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Profunctor import left_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Profunctor import right_  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Profunctor import unleft  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Profunctor import unright  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Rmapped  #18 (line in Coconut source)
from prelude.Data.Profunctor.Internal import Within  #18 (line in Coconut source)


def _from_either(e: Either) -> T.Any:  #21 (line in Coconut source)
    return e.x  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_either)  #21 (line in Coconut source)


def _on_left(f: _coconut.typing.Callable[[T.Any], T.Any]) -> _coconut.typing.Callable[[Either], Either]:  #24 (line in Coconut source)
    return _coconut_partial(either, _coconut_base_compose(f, (Left, 0, False)), Right)  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_left)  #24 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def _to_right(e: Either) -> Either:  #27 (line in Coconut source)
        """Either (Either a b) c -> Either a (Either b c)"""  #27 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #27 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #27 (line in Coconut source)
                pass  #27 (line in Coconut source)
            elif _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #27 (line in Coconut source)
                _coconut.match_unhandled(e)  #27 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Left)(e)[0]  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #27 (line in Coconut source)
                    pass  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #27 (line in Coconut source)
            else:  #27 (line in Coconut source)
                _coconut.match_must_be_total(e)  #27 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        if _coconut.isinstance(e, Left) and _coconut.bool():  #30 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Left)(e)[0]  #30 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #30 (line in Coconut source)
            x = _coconut.fields_of(Left)(_coconut_case_item_0)[0]  #30 (line in Coconut source)
            return Left(x)  #30 (line in Coconut source)
        if _coconut.isinstance(e, Left) and _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Left)(e)[0]  #31 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #31 (line in Coconut source)
            y = _coconut.fields_of(Right)(_coconut_case_item_1)[0]  #31 (line in Coconut source)
            return Right(Left(y))  #31 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #32 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #32 (line in Coconut source)
            return Right(_coconut_case_e_0)  #32 (line in Coconut source)


        raise _coconut.NotImplementedError  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Either', "return": 'Either'})  #28 (line in Coconut source)
    def _to_right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """Either (Either a b) c -> Either a (Either b c)"""  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left):  #30 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #30 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #30 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Left):  #30 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #30 (line in Coconut source)
                                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)

                return _coconut_tail_call_of(Left)(x)  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left):  #31 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #31 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #31 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Right):  #31 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #31 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_7[0]  #31 (line in Coconut source)
                                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Left(y))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right):  #32 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_8  #32 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                e = _coconut_match_set_name_e  #32 (line in Coconut source)

                return _coconut_tail_call_of(Right)(e)  #32 (line in Coconut source)



        if _coconut_match_check_0 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_right:', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def _to_left(e: Either) -> Either:  #35 (line in Coconut source)
        """Either a (Either b c) -> Either (Either a b) c"""  #35 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #35 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #35 (line in Coconut source)
                pass  #35 (line in Coconut source)
            elif _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #35 (line in Coconut source)
                _coconut.match_unhandled(e)  #35 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(Right)(e)[0]  #35 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #35 (line in Coconut source)
                    pass  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #35 (line in Coconut source)
            else:  #35 (line in Coconut source)
                _coconut.match_must_be_total(e)  #35 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #38 (line in Coconut source)
            _coconut_case_e_1 = e  #38 (line in Coconut source)
            return Left(_coconut_case_e_1)  #38 (line in Coconut source)
        if _coconut.isinstance(e, Right) and _coconut.bool():  #39 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Right)(e)[0]  #39 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #39 (line in Coconut source)
            y = _coconut.fields_of(Left)(_coconut_case_item_2)[0]  #39 (line in Coconut source)
            return Left(Right(y))  #39 (line in Coconut source)
        if _coconut.isinstance(e, Right) and _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_e_2 = _coconut_sentinel  #40 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Right)(e)[0]  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Right)  #40 (line in Coconut source)
            return _coconut_case_e_2  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Either', "return": 'Either'})  #36 (line in Coconut source)
    def _to_left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """Either a (Either b c) -> Either (Either a b) c"""  #35 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left):  #38 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_10  #38 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                e = _coconut_match_set_name_e  #38 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Right):  #39 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #39 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #39 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Left):  #39 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #39 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_15[0]  #39 (line in Coconut source)
                                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                    _coconut_match_check_1 = True  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                y = _coconut_match_set_name_y  #39 (line in Coconut source)

                return _coconut_tail_call_of(Left)(Right(y))  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Right):  #40 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_17[0]  #40 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #40 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Right):  #40 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #40 (line in Coconut source)
                                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                    _coconut_match_check_1 = True  #40 (line in Coconut source)
            if _coconut_match_check_1:  #40 (line in Coconut source)
                e = _coconut_match_set_name_e  #40 (line in Coconut source)

                return e  #40 (line in Coconut source)



        if _coconut_match_check_1 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_left:', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




class TambaraSum(_coconut.typing.NamedTuple("TambaraSum", [("runTambaraSum", 'T.Any')]), Rmapped, Wrapper):  #43 (line in Coconut source)
    """
    newtype TambaraSum p a b = TambaraSum {runTambaraSum :: forall c. p (Either a c) (Either b c)}
    -- the cofree Choice profunctor
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('runTambaraSum',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        runTambaraSum: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTambaraSum,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> TambaraSum:  #49 (line in Coconut source)
        return TambaraSum(dimap(_on_left(f), _on_left(g), self.runTambaraSum))  #50 (line in Coconut source)


    def __left__(self) -> T.Any:  #52 (line in Coconut source)
        return self.__biextend__(ident).runTambaraSum  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> TambaraSum:  #55 (line in Coconut source)
        return TambaraSum(_on_left(func))  #55 (line in Coconut source)


    def __andThen__(self, other: TambaraSum) -> TambaraSum:  #57 (line in Coconut source)
        return TambaraSum((andThen)(self.runTambaraSum, other.runTambaraSum))  #58 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> TambaraSum:  #60 (line in Coconut source)
        return TambaraSum(nat(self.runTambaraSum))  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #62 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(Left, _from_either, self.runTambaraSum)  #62 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[TambaraSum], T.Any]) -> TambaraSum:  #64 (line in Coconut source)
        return TambaraSum(func(TambaraSum(dimap(_to_right, _to_left, self.runTambaraSum))))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTambaraSum',))  #65 (line in Coconut source)

runTambaraSum = ((lambda _coconut_obj: _coconut_obj.runTambaraSum) if TYPE_CHECKING else _coconut.operator.attrgetter("runTambaraSum"))  #68 (line in Coconut source)


def tambaraSum(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> TambaraSum:  #71 (line in Coconut source)
    """
    tambaraSum :: Choice p => (p :-> q) -> p :-> TambaraSum q
    """  #74 (line in Coconut source)
    return TambaraSum(nat(left_(p)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tambaraSum)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def untambaraSum(nat: _coconut.typing.Callable[[T.Any], TambaraSum], p: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    untambaraSum :: Profunctor q => (p :-> TambaraSum q) -> p :-> q
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untambaraSum)  #78 (line in Coconut source)


class PastroSum(_coconut.typing.NamedTuple("PastroSum", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], T.Any]')]), Rmapped):  #85 (line in Coconut source)
    """
    data PastroSum p a b = forall x y z. PastroSum (Either y z -> b) (p x y) (a -> Either x z)
    -- the free Choice profunctor
    """  #89 (line in Coconut source)

    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #85 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #85 (line in Coconut source)
        inner: T.Any  #85 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> PastroSum:  #91 (line in Coconut source)
        return PastroSum(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #92 (line in Coconut source)


    def __left__(self) -> PastroSum:  #94 (line in Coconut source)
        return PastroSum(  #95 (line in Coconut source)
            _coconut_base_compose(_to_left, (_on_left(self.after), 0, False)),  #96 (line in Coconut source)
            self.inner,  #97 (line in Coconut source)
            _coconut_base_compose(_on_left(self.before), (_to_right, 0, False)))  #98 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> PastroSum:  #101 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(inner=nat(self.inner))  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    def __bireturn__(p: T.Any) -> PastroSum:  #104 (line in Coconut source)
        return PastroSum(_from_either, p, Left)  #104 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], PastroSum]) -> PastroSum:  #106 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #112 (line in Coconut source)

        return PastroSum(  #107 (line in Coconut source)
            _coconut_base_compose(_to_left, (_on_left(_coconut_where_inside_0.after), 0, False), (self.after, 0, False)),  #108 (line in Coconut source)
            _coconut_where_inside_0.inner,  #109 (line in Coconut source)
            _coconut_base_compose(self.before, (_on_left(_coconut_where_inside_0.before), 0, False), (_to_right, 0, False)))  #110 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    def __unit__(p: T.Any) -> TambaraSum:  #115 (line in Coconut source)
        return TambaraSum(PastroSum(ident, p, ident))  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __counit__(self) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(self.before, self.after, self.inner.runTambaraSum)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #117 (line in Coconut source)

class CotambaraSum(_coconut.typing.NamedTuple("CotambaraSum", [("nat", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any')]), Within, Rmapped):  #120 (line in Coconut source)
    """
    data CotambaraSum q a b = forall r. Cochoice r => CotambaraSum (r :-> q) (r a b)
    -- the cofree Cochoice profunctor
    """  #124 (line in Coconut source)

    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('nat', 'inner')  #120 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        nat: _coconut.typing.Callable[[T.Any], T.Any]  #120 (line in Coconut source)
        inner: T.Any  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nat, inner,) = _coconut.data_field_getters(2)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> CotambaraSum:  #126 (line in Coconut source)
        return CotambaraSum(self.nat, func(self.inner))  #126 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CotambaraSum:  #128 (line in Coconut source)
        return CotambaraSum(_coconut_base_compose(self.nat, (nat, 0, False)), self.inner)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #130 (line in Coconut source)
        return _coconut_tail_call_of(self.nat)(self.inner)  #130 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[CotambaraSum], T.Any]) -> CotambaraSum:  #132 (line in Coconut source)
        return CotambaraSum(func, self)  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nat', 'inner'))  #132 (line in Coconut source)

def cotambaraSum(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> CotambaraSum:  #135 (line in Coconut source)
    """
    cotambaraSum :: Cochoice p => (p :-> q) -> p :-> CotambaraSum q
    """  #138 (line in Coconut source)
    return CotambaraSum(nat, p)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotambaraSum)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def uncotambaraSum(nat: _coconut.typing.Callable[[T.Any], CotambaraSum], p: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    uncotambaraSum :: Profunctor q => (p :-> CotambaraSum q) -> p :-> q
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncotambaraSum)  #142 (line in Coconut source)


class CopastroSum(_coconut.typing.NamedTuple("CopastroSum", [("runCopastroSum", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]), Within, Rmapped, Wrapper):  #149 (line in Coconut source)
    """
    newtype CopastroSum p a b = CopastroSum {runCopastroSum :: forall r. Cochoice r => (forall x y. p x y -> r x y) -> r a b}
    -- the free Cochoice profunctor
    """  #153 (line in Coconut source)

    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('runCopastroSum',)  #149 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        runCopastroSum: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCopastroSum,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> CopastroSum:  #155 (line in Coconut source)
        return CopastroSum(_coconut_base_compose(self.runCopastroSum, (func, 0, False)))  #155 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CopastroSum:  #157 (line in Coconut source)
        return CopastroSum(lambda n: self.runCopastroSum(_coconut_base_compose(nat, (n, 0, False))))  #157 (line in Coconut source)


    @staticmethod  #159 (line in Coconut source)
    def __bireturn__(p: T.Any) -> CopastroSum:  #160 (line in Coconut source)
        return CopastroSum(lambda n: n(p))  #160 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], CopastroSum]) -> CopastroSum:  #162 (line in Coconut source)
        return CopastroSum(lambda n: self.runCopastroSum(lambda x: func(x).runCopastroSum(n)))  #163 (line in Coconut source)


    @staticmethod  #165 (line in Coconut source)
    def __unit__(p: T.Any) -> CotambaraSum:  #166 (line in Coconut source)
        return CotambaraSum(ident, CopastroSum.__bireturn__(p))  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def __counit__(self) -> T.Any:  #168 (line in Coconut source)
        return _coconut_tail_call_of(self.runCopastroSum(ident).__biextract__)()  #168 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCopastroSum',))  #168 (line in Coconut source)

runCopastroSum = ((lambda _coconut_obj: _coconut_obj.runCopastroSum) if TYPE_CHECKING else _coconut.operator.attrgetter("runCopastroSum"))  #171 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "left_",  #175 (line in Coconut source)
    "right_",  #176 (line in Coconut source)
    "TambaraSum",  #177 (line in Coconut source)
    "runTambaraSum",  #178 (line in Coconut source)
    "tambaraSum",  #179 (line in Coconut source)
    "untambaraSum",  #180 (line in Coconut source)
    "PastroSum",  #181 (line in Coconut source)
    "unleft",  #182 (line in Coconut source)
    "unright",  #183 (line in Coconut source)
    "CotambaraSum",  #184 (line in Coconut source)
    "cotambaraSum",  #185 (line in Coconut source)
    "uncotambaraSum",  #186 (line in Coconut source)
    "CopastroSum",  #187 (line in Coconut source)
    "runCopastroSum"]  #188 (line in Coconut source)
