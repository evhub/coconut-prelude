#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91e793b1

# Compiled with Coconut version 3.4.0-post_dev142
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

from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Control.Category import andThen  #10 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #11 (line in Coconut source)
from prelude.Data.Profunctor import left_  #11 (line in Coconut source)
from prelude.Data.Profunctor import right_  #11 (line in Coconut source)
from prelude.Data.Profunctor import unleft  #11 (line in Coconut source)
from prelude.Data.Profunctor import unright  #11 (line in Coconut source)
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
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #27 (line in Coconut source)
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
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #30 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Left)  #30 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_0))[0]  #30 (line in Coconut source)
            return Left(x)  #30 (line in Coconut source)
        if _coconut.isinstance(e, Left) and _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #31 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #31 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #31 (line in Coconut source)
            return Right(Left(y))  #31 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #32 (line in Coconut source)
            _coconut_case_e_0 = _coconut_sentinel  #32 (line in Coconut source)
            return Right(_coconut_case_e_0)  #32 (line in Coconut source)


        raise _coconut.NotImplementedError  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Either', "return": 'Either'})  #27 (line in Coconut source)
    def _to_right(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """Either (Either a b) c -> Either a (Either b c)"""  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        if not TYPE_CHECKING:  #27 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if not TYPE_CHECKING:  #30 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 1 else False  #30 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #30 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #30 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #30 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #30 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_3[0]  #30 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                        _coconut_match_check_0 = True  #30 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #30 (line in Coconut source)
                                    _coconut_match_check_0 = None  #30 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #30 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #30 (line in Coconut source)
                            _coconut_match_check_0 = None  #30 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Left, 'Left', 1, ())  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    x = _coconut_match_set_name_x  #30 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(x)  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #31 (line in Coconut source)
                if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #31 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #31 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #31 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #31 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #31 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #31 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #31 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_7[0]  #31 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #31 (line in Coconut source)
                                    _coconut_match_check_0 = None  #31 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #31 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #31 (line in Coconut source)
                            _coconut_match_check_0 = None  #31 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    y = _coconut_match_set_name_y  #31 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(Left(y))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #32 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_8  #32 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #32 (line in Coconut source)
                        _coconut_match_check_0 = None  #32 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                e = _coconut_match_set_name_e  #32 (line in Coconut source)

                return _coconut_tail_call_of(Right)(e)  #32 (line in Coconut source)



        if not _coconut_match_check_0:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_right', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #27 (line in Coconut source)




if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def _to_left(e: Either) -> Either:  #35 (line in Coconut source)
        """Either a (Either b c) -> Either (Either a b) c"""  #35 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #35 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #35 (line in Coconut source)
                pass  #35 (line in Coconut source)
            elif _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #35 (line in Coconut source)
                _coconut.match_unhandled(e)  #35 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #35 (line in Coconut source)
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
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #39 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #39 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_2))[0]  #39 (line in Coconut source)
            return Left(Right(y))  #39 (line in Coconut source)
        if _coconut.isinstance(e, Right) and _coconut.bool():  #40 (line in Coconut source)
            _coconut_case_e_2 = _coconut_sentinel  #40 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #40 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Right)  #40 (line in Coconut source)
            return _coconut_case_e_2  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Either', "return": 'Either'})  #35 (line in Coconut source)
    def _to_left(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """Either a (Either b c) -> Either (Either a b) c"""  #35 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not TYPE_CHECKING:  #35 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_sentinel  #35 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #38 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #38 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_11  #38 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Left, 'Left', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #38 (line in Coconut source)
                        if not _coconut_match_kwargs:  #38 (line in Coconut source)
                            _coconut_match_check_1 = True  #38 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #38 (line in Coconut source)
                        _coconut_match_check_1 = None  #38 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, Left, 'Left', 1, ())  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                e = _coconut_match_set_name_e  #38 (line in Coconut source)

                return _coconut_tail_call_of(Left)(e)  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            if not TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) if _coconut_match_args_len == 1 else False  #39 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #39 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #39 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_13, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #39 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_10[0]  #39 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #39 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                                if _coconut_match_temp_15 is not None:  #39 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_15[0]  #39 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                        _coconut_match_check_1 = True  #39 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #39 (line in Coconut source)
                                    _coconut_match_check_1 = None  #39 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_14, Left, 'Left', 1, ())  #39 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #39 (line in Coconut source)
                            _coconut_match_check_1 = None  #39 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_13, Right, 'Right', 1, ())  #39 (line in Coconut source)
                if _coconut_match_check_1:  #39 (line in Coconut source)
                    y = _coconut_match_set_name_y  #39 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(Right(y))  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #40 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #40 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_10 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #40 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_e = _coconut_match_temp_17[0]  #40 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #40 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_18, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #40 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Right, 'Right', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                                if _coconut_match_temp_19 is not None:  #40 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                        _coconut_match_check_1 = True  #40 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #40 (line in Coconut source)
                                    _coconut_match_check_1 = None  #40 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_18, Right, 'Right', 1, ())  #40 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #40 (line in Coconut source)
                            _coconut_match_check_1 = None  #40 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_16, Right, 'Right', 1, ())  #40 (line in Coconut source)
                if _coconut_match_check_1:  #40 (line in Coconut source)
                    e = _coconut_match_set_name_e  #40 (line in Coconut source)

                    return e  #40 (line in Coconut source)



        if not _coconut_match_check_1:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_left', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #35 (line in Coconut source)




class TambaraSum(_coconut.NamedTuple("TambaraSum", [("runTambaraSum", 'T.Any')]), Rmapped, Wrapper):  #43 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        runTambaraSum: T.Any  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runTambaraSum,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #43 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #43 (line in Coconut source)
        __iter_getitem__ = None  #43 (line in Coconut source)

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
        return TambaraSum(  #60 (line in Coconut source)
            nat(self.runTambaraSum))  #61 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(Left, _from_either, self.runTambaraSum)  #64 (line in Coconut source)


    def __biextend__(self, func: _coconut.typing.Callable[[TambaraSum], T.Any]) -> TambaraSum:  #66 (line in Coconut source)
        return TambaraSum(func(TambaraSum(dimap(_to_right, _to_left, self.runTambaraSum))))  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runTambaraSum',))  #67 (line in Coconut source)

runTambaraSum = ((lambda _coconut_obj: _coconut_obj.runTambaraSum) if TYPE_CHECKING else _coconut.operator.attrgetter("runTambaraSum"))  #70 (line in Coconut source)


def tambaraSum(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> TambaraSum:  #73 (line in Coconut source)
    """
    tambaraSum :: Choice p => (p :-> q) -> p :-> TambaraSum q
    """  #76 (line in Coconut source)
    return TambaraSum(nat(left_(p)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tambaraSum)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def untambaraSum(nat: _coconut.typing.Callable[[T.Any], TambaraSum], p: T.Any) -> T.Any:  #80 (line in Coconut source)
    """
    untambaraSum :: Profunctor q => (p :-> TambaraSum q) -> p :-> q
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untambaraSum)  #80 (line in Coconut source)


class PastroSum(_coconut.NamedTuple("PastroSum", [("after", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any'), ("before", '_coconut.typing.Callable[[T.Any], T.Any]')]), Rmapped):  #87 (line in Coconut source)
    """
    data PastroSum p a b = forall x y z. PastroSum (Either y z -> b) (p x y) (a -> Either x z)
    -- the free Choice profunctor
    """  #91 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('after', 'inner', 'before')  #87 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        after: _coconut.typing.Callable[[T.Any], T.Any]  #87 (line in Coconut source)
        inner: T.Any  #87 (line in Coconut source)
        before: _coconut.typing.Callable[[T.Any], T.Any]  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (after, inner, before,) = _coconut.data_field_getters(3)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #87 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #87 (line in Coconut source)
        __iter_getitem__ = None  #87 (line in Coconut source)

    def __dimap__(self, f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any]) -> PastroSum:  #93 (line in Coconut source)
        return PastroSum(_coconut_base_compose(self.after, (g, 0, False)), self.inner, _coconut_base_compose(f, (self.before, 0, False)))  #94 (line in Coconut source)


    def __left__(self) -> PastroSum:  #96 (line in Coconut source)
        return PastroSum(  #97 (line in Coconut source)
            _coconut_base_compose(_to_left, (_on_left(self.after), 0, False)),  #98 (line in Coconut source)
            self.inner,  #99 (line in Coconut source)
            _coconut_base_compose(_on_left(self.before), (_to_right, 0, False)))  #100 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> PastroSum:  #103 (line in Coconut source)
        return _coconut_tail_call_of((self)._replace)(  #103 (line in Coconut source)
            inner=nat(self.inner))  #104 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    def __bireturn__(p: T.Any) -> PastroSum:  #108 (line in Coconut source)
        return PastroSum(_from_either, p, Left)  #108 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], PastroSum]) -> PastroSum:  #110 (line in Coconut source)
        _coconut_where_inside_0 = func(self.inner)  #116 (line in Coconut source)

        return PastroSum(  #111 (line in Coconut source)
            _coconut_base_compose(_to_left, (_on_left(_coconut_where_inside_0.after), 0, False), (self.after, 0, False)),  #112 (line in Coconut source)
            _coconut_where_inside_0.inner,  #113 (line in Coconut source)
            _coconut_base_compose(self.before, (_on_left(_coconut_where_inside_0.before), 0, False), (_to_right, 0, False)))  #114 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    def __unit__(p: T.Any) -> TambaraSum:  #119 (line in Coconut source)
        return TambaraSum(PastroSum(ident, p, ident))  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __counit__(self) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(dimap)(  #121 (line in Coconut source)
            self.before, self.after, self.inner.runTambaraSum)  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('after', 'inner', 'before'))  #121 (line in Coconut source)

class CotambaraSum(_coconut.NamedTuple("CotambaraSum", [("nat", '_coconut.typing.Callable[[T.Any], T.Any]'), ("inner", 'T.Any')]), Within, Rmapped):  #126 (line in Coconut source)
    """
    data CotambaraSum q a b = forall r. Cochoice r => CotambaraSum (r :-> q) (r a b)
    -- the cofree Cochoice profunctor
    """  #130 (line in Coconut source)

    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('nat', 'inner')  #126 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        nat: _coconut.typing.Callable[[T.Any], T.Any]  #126 (line in Coconut source)
        inner: T.Any  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nat, inner,) = _coconut.data_field_getters(2)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #126 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #126 (line in Coconut source)
        __iter_getitem__ = None  #126 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> CotambaraSum:  #132 (line in Coconut source)
        return CotambaraSum(  #132 (line in Coconut source)
            self.nat, func(self.inner))  #133 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CotambaraSum:  #136 (line in Coconut source)
        return CotambaraSum(  #136 (line in Coconut source)
            _coconut_base_compose(self.nat, (nat, 0, False)), self.inner)  #137 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __biextract__(self) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(self.nat)(self.inner)  #140 (line in Coconut source)


    def __biextend__(  #142 (line in Coconut source)
        self,  #143 (line in Coconut source)
        func: _coconut.typing.Callable[[CotambaraSum], T.Any]) -> CotambaraSum:  #144 (line in Coconut source)
        return CotambaraSum(func, self)  #145 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nat', 'inner'))  #142 (line in Coconut source)

def cotambaraSum(nat: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> CotambaraSum:  #148 (line in Coconut source)
    """
    cotambaraSum :: Cochoice p => (p :-> q) -> p :-> CotambaraSum q
    """  #151 (line in Coconut source)
    return CotambaraSum(nat, p)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cotambaraSum)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def uncotambaraSum(nat: _coconut.typing.Callable[[T.Any], CotambaraSum], p: T.Any) -> T.Any:  #155 (line in Coconut source)
    """
    uncotambaraSum :: Profunctor q => (p :-> CotambaraSum q) -> p :-> q
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(nat(p).__biextract__)()  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncotambaraSum)  #155 (line in Coconut source)


class CopastroSum(_coconut.NamedTuple("CopastroSum", [("runCopastroSum", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]')]),  #162 (line in Coconut source)
    Within, Rmapped, Wrapper):  #164 (line in Coconut source)
    """
    newtype CopastroSum p a b = CopastroSum {runCopastroSum :: forall r. Cochoice r => (forall x y. p x y -> r x y) -> r a b}
    -- the free Cochoice profunctor
    """  #168 (line in Coconut source)

    __slots__ = ()  #162 (line in Coconut source)
    _coconut_is_data = True  #162 (line in Coconut source)
    __match_args__ = ('runCopastroSum',)  #162 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #162 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #162 (line in Coconut source)
    def __eq__(self, other):  #162 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #162 (line in Coconut source)
    def __hash__(self):  #162 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #162 (line in Coconut source)
    if not TYPE_CHECKING:  #162 (line in Coconut source)
        runCopastroSum: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #162 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #162 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #162 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #162 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #162 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #162 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runCopastroSum,) = _coconut.data_field_getters(1)  #162 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #162 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #162 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #162 (line in Coconut source)
        __iter_getitem__ = None  #162 (line in Coconut source)

    def __within__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> CopastroSum:  #170 (line in Coconut source)
        return CopastroSum(  #170 (line in Coconut source)
            _coconut_base_compose(self.runCopastroSum, (func, 0, False)))  #171 (line in Coconut source)


    def __bifmap__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> CopastroSum:  #174 (line in Coconut source)
        return CopastroSum(  #174 (line in Coconut source)
            lambda n: self.runCopastroSum(_coconut_base_compose(nat, (n, 0, False))))  #175 (line in Coconut source)


    @staticmethod  #178 (line in Coconut source)
    def __bireturn__(p: T.Any) -> CopastroSum:  #179 (line in Coconut source)
        return CopastroSum(lambda n: n(p))  #179 (line in Coconut source)


    def __bibind__(self, func: _coconut.typing.Callable[[T.Any], CopastroSum]) -> CopastroSum:  #181 (line in Coconut source)
        return CopastroSum(lambda n: self.runCopastroSum(lambda x: func(x).runCopastroSum(n)))  #182 (line in Coconut source)


    @staticmethod  #184 (line in Coconut source)
    def __unit__(p: T.Any) -> CotambaraSum:  #185 (line in Coconut source)
        return CotambaraSum(  #185 (line in Coconut source)
            ident, CopastroSum.__bireturn__(p))  #186 (line in Coconut source)


    @_coconut_tco  #189 (line in Coconut source)
    def __counit__(self) -> T.Any:  #189 (line in Coconut source)
        return _coconut_tail_call_of(self.runCopastroSum(ident).__biextract__)()  #189 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runCopastroSum',))  #189 (line in Coconut source)

runCopastroSum = ((lambda _coconut_obj: _coconut_obj.runCopastroSum) if TYPE_CHECKING else _coconut.operator.attrgetter("runCopastroSum"))  #192 (line in Coconut source)


__all__ = [  #195 (line in Coconut source)
    "left_",  #196 (line in Coconut source)
    "right_",  #197 (line in Coconut source)
    "TambaraSum",  #198 (line in Coconut source)
    "runTambaraSum",  #199 (line in Coconut source)
    "tambaraSum",  #200 (line in Coconut source)
    "untambaraSum",  #201 (line in Coconut source)
    "PastroSum",  #202 (line in Coconut source)
    "unleft",  #203 (line in Coconut source)
    "unright",  #204 (line in Coconut source)
    "CotambaraSum",  #205 (line in Coconut source)
    "cotambaraSum",  #206 (line in Coconut source)
    "uncotambaraSum",  #207 (line in Coconut source)
    "CopastroSum",  #208 (line in Coconut source)
    "runCopastroSum"]  #209 (line in Coconut source)
