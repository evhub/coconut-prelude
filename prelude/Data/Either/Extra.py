#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b1f004d

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Data/Either/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Either.Extra (the extra package): more functions on Eithers, along with
everything in Data.Either.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Either")  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Either import *  # NOQA (re-exported)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #10 (line in Coconut source)
import prelude.Data.Either as _Either  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
    def fromEither(e: Either[_coconut_typevar_A_0, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #14 (line in Coconut source)
        """
    fromEither :: Either a a -> a
    """  #14 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #14 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #14 (line in Coconut source)
                pass  #14 (line in Coconut source)
            else:  #14 (line in Coconut source)
                _coconut.match_must_be_total(e)  #14 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #19 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #19 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #19 (line in Coconut source)
            return _coconut_case_x_0  #19 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #20 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #20 (line in Coconut source)
            return _coconut_case_x_1  #20 (line in Coconut source)


        raise _coconut.NotImplementedError  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    @_coconut_match_params('1 e')  #14 (line in Coconut source)
    def fromEither(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #14 (line in Coconut source)
        """
    fromEither :: Either a a -> a
    """  #14 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #14 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #14 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #14 (line in Coconut source)
        if not _coconut_match_check_0:  #19 (line in Coconut source)
            if _coconut_match_args_len == 1:  #19 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #19 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #19 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #19 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #19 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #19 (line in Coconut source)
                        if not _coconut_match_kwargs:  #19 (line in Coconut source)
                            _coconut_match_check_0 = True  #19 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #19 (line in Coconut source)
                        _coconut_match_check_0 = None  #19 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                x = _coconut_match_set_name_x  #19 (line in Coconut source)

                return x  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #20 (line in Coconut source)
            if _coconut_match_args_len == 1:  #20 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #20 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #20 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #20 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #20 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #20 (line in Coconut source)
                        _coconut_match_check_0 = None  #20 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Right, 'Right', 1, ())  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                x = _coconut_match_set_name_x  #20 (line in Coconut source)

                return x  #20 (line in Coconut source)



        if not _coconut_match_check_0:  #14 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEither[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #14 (line in Coconut source)




if TYPE_CHECKING:  #23 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    def fromLeft_(e: Either[_coconut_typevar_A_1, T.Any]) -> _coconut_typevar_A_1:  #23 (line in Coconut source)
        """
    fromLeft' :: Either l r -> l
    -- an error if it's a Right
    """  #23 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #23 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #23 (line in Coconut source)
                pass  #23 (line in Coconut source)
            else:  #23 (line in Coconut source)
                _coconut.match_must_be_total(e)  #23 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #29 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Left)(e))[0]  #29 (line in Coconut source)
            return x  #29 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #30 (line in Coconut source)
            return error("fromLeft', given a Right")  #30 (line in Coconut source)


        raise _coconut.NotImplementedError  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    @_coconut_tco  #23 (line in Coconut source)
    @_coconut_match_params('1 e')  #23 (line in Coconut source)
    def fromLeft_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #23 (line in Coconut source)
        """
    fromLeft' :: Either l r -> l
    -- an error if it's a Right
    """  #23 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #23 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #23 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #23 (line in Coconut source)
        if not _coconut_match_check_1:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #29 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Left, 'Left', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #29 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_1 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #29 (line in Coconut source)
                        _coconut_match_check_1 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Left, 'Left', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_1:  #29 (line in Coconut source)
                x = _coconut_match_set_name_x  #29 (line in Coconut source)

                return x  #29 (line in Coconut source)

        if not _coconut_match_check_1:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #30 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #30 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Right, 'Right', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #30 (line in Coconut source)
                        if not _coconut_match_kwargs:  #30 (line in Coconut source)
                            _coconut_match_check_1 = True  #30 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #30 (line in Coconut source)
                        _coconut_match_check_1 = None  #30 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Right, 'Right', 1, ())  #30 (line in Coconut source)
            if _coconut_match_check_1:  #30 (line in Coconut source)

                return _coconut_tail_call_of(error)("fromLeft', given a Right")  #30 (line in Coconut source)



        if not _coconut_match_check_1:  #23 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromLeft_[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #23 (line in Coconut source)




if TYPE_CHECKING:  #33 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def fromRight_(e: Either[T.Any, _coconut_typevar_B_0]) -> _coconut_typevar_B_0:  #33 (line in Coconut source)
        """
    fromRight' :: Either l r -> r
    -- an error if it's a Left
    """  #33 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #33 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #33 (line in Coconut source)
                pass  #33 (line in Coconut source)
            else:  #33 (line in Coconut source)
                _coconut.match_must_be_total(e)  #33 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #39 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #39 (line in Coconut source)
            return x  #39 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #40 (line in Coconut source)
            return error("fromRight', given a Left")  #40 (line in Coconut source)


        raise _coconut.NotImplementedError  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('1 e')  #33 (line in Coconut source)
    def fromRight_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    fromRight' :: Either l r -> r
    -- an error if it's a Left
    """  #33 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_2:  #39 (line in Coconut source)
            if _coconut_match_args_len == 1:  #39 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #39 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Right, 'Right', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_2 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #39 (line in Coconut source)
                        _coconut_match_check_2 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_8, Right, 'Right', 1, ())  #39 (line in Coconut source)
            if _coconut_match_check_2:  #39 (line in Coconut source)
                x = _coconut_match_set_name_x  #39 (line in Coconut source)

                return x  #39 (line in Coconut source)

        if not _coconut_match_check_2:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #40 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_2 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #40 (line in Coconut source)
                        _coconut_match_check_2 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #40 (line in Coconut source)
            if _coconut_match_check_2:  #40 (line in Coconut source)

                return _coconut_tail_call_of(error)("fromRight', given a Left")  #40 (line in Coconut source)



        if not _coconut_match_check_2:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRight_[B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #33 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def eitherToMaybe(e: Either[T.Any, _coconut_typevar_B_1]) -> Maybe[_coconut_typevar_B_1]:  #43 (line in Coconut source)
        """
    eitherToMaybe :: Either a b -> Maybe b
    """  #43 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #43 (line in Coconut source)
            if _coconut.isinstance(e, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(e, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #43 (line in Coconut source)
                pass  #43 (line in Coconut source)
            else:  #43 (line in Coconut source)
                _coconut.match_must_be_total(e)  #43 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut.isinstance(e, Right):  #48 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(e))[0]  #48 (line in Coconut source)
            return Just(x)  #48 (line in Coconut source)
        if _coconut.isinstance(e, Left):  #49 (line in Coconut source)
            return nothing  #49 (line in Coconut source)


        raise _coconut.NotImplementedError  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('1 e')  #43 (line in Coconut source)
    def eitherToMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    eitherToMaybe :: Either a b -> Maybe b
    """  #43 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        if not _coconut_match_check_3:  #48 (line in Coconut source)
            if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #48 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #48 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #48 (line in Coconut source)
                        if not _coconut_match_kwargs:  #48 (line in Coconut source)
                            _coconut_match_check_3 = True  #48 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #48 (line in Coconut source)
                        _coconut_match_check_3 = None  #48 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #48 (line in Coconut source)
            if _coconut_match_check_3:  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #48 (line in Coconut source)

        if not _coconut_match_check_3:  #49 (line in Coconut source)
            if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #49 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Left, 'Left', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_3 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #49 (line in Coconut source)
                        _coconut_match_check_3 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_14, Left, 'Left', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_3:  #49 (line in Coconut source)

                return nothing  #49 (line in Coconut source)



        if not _coconut_match_check_3:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eitherToMaybe[B]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #43 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def maybeToEither(err: _coconut_typevar_A_2, m: Maybe[_coconut_typevar_B_2]) -> Either[_coconut_typevar_A_2, _coconut_typevar_B_2]:  #52 (line in Coconut source)
    """
    maybeToEither :: a -> Maybe b -> Either a b
    -- err if m is Nothing
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(err), Right, m)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToEither)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def mapLeft(func: _coconut.typing.Callable[[T.Any], T.Any], e: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #60 (line in Coconut source)
    """
    mapLeft :: (a -> c) -> Either a b -> Either c b
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(func, ident, e)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapLeft)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def mapRight(func: _coconut.typing.Callable[[T.Any], T.Any], e: Either[T.Any, T.Any]) -> Either[T.Any, T.Any]:  #67 (line in Coconut source)
    """
    mapRight :: (b -> c) -> Either a b -> Either a c
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(bimap)(ident, func, e)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRight)  #67 (line in Coconut source)


__all__ = [  #74 (line in Coconut source)
    "fromEither",  #75 (line in Coconut source)
    "fromLeft_",  #76 (line in Coconut source)
    "fromRight_",  #77 (line in Coconut source)
    "eitherToMaybe",  #78 (line in Coconut source)
    "maybeToEither",  #79 (line in Coconut source)
    "mapLeft",  #80 (line in Coconut source)
    "mapRight"]  #81 (line in Coconut source)
__all__.extend(_Either.__all__)  # NOQA (re-exported; pyright reads this form)  #83 (line in Coconut source)
