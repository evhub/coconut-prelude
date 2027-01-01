#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5879f4b5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Haxl/Core/Parallel.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Core.Parallel: computations that can be over before all of their parts are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.types import Either  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.Haxl.Core.Exception import CriticalError  #8 (line in Coconut source)
from prelude.Haxl.Core.Monad import Blocked  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import Done  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import Enter  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import Env  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import GenHaxl  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import IVar  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import Result  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import addJob  #9 (line in Coconut source)
from prelude.Haxl.Core.Monad import nullHaxl  #9 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def biselect(xs: T.Any, ys: T.Any) -> GenHaxl:  #22 (line in Coconut source)
    """
    biselect
        :: GenHaxl u w (Either a b) -> GenHaxl u w (Either a c) -> GenHaxl u w (Either a (b, c))
    -- runs two computations at the same time, until one of them is a Left, or
    --  both are Right
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(_selecting)(ident, ident, Left, Right, xs, ys)  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biselect)  #22 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _selecting(  #32 (line in Coconut source)
    first: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #33 (line in Coconut source)
    second: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #34 (line in Coconut source)
    left: _coconut.typing.Callable[[T.Any], T.Any],  #35 (line in Coconut source)
    right: _coconut.typing.Callable[[T.Any], T.Any],  #36 (line in Coconut source)
    xs: T.Any,  #37 (line in Coconut source)
    ys: T.Any  #38 (line in Coconut source)
    ) -> GenHaxl:  #39 (line in Coconut source)
    """biselect, given what makes the results into Eithers, and what to make of its result."""  #40 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        def finish(x: Either[T.Any, T.Any], y: Either[T.Any, T.Any]) -> Result:  #42 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #42 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #42 (line in Coconut source)
                    pass  #42 (line in Coconut source)
                elif _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #42 (line in Coconut source)
                    _coconut.match_unhandled(x)  #42 (line in Coconut source)
                    if _coconut.isinstance(y, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(y, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #42 (line in Coconut source)
                        pass  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut.match_unhandled(x)  #42 (line in Coconut source)
                    if _coconut.isinstance(y, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #42 (line in Coconut source)
                        pass  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        _coconut.match_must_be_total(y)  #42 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
            if _coconut.isinstance(x, Left):  #44 (line in Coconut source)
                _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #44 (line in Coconut source)
                return Done(left(_coconut_case_a_0))  #44 (line in Coconut source)
            if _coconut.isinstance(y, Left):  #45 (line in Coconut source)
                _coconut_case_a_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(y))[0]  #45 (line in Coconut source)
                return Done(left(_coconut_case_a_1))  #45 (line in Coconut source)
            _coconut_case_item_0 = x  #46 (line in Coconut source)
            _coconut_case_item_1 = y  #46 (line in Coconut source)
            if _coconut.bool():  #46 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Right)  #46 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Right)  #46 (line in Coconut source)
                b = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_0))[0]  #46 (line in Coconut source)
                c = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #46 (line in Coconut source)
                return Done(right((b, c)))  #46 (line in Coconut source)

            raise _coconut.NotImplementedError  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_tco  #42 (line in Coconut source)
        @_coconut_match_params('2 x, y', {"x": 'Either[T.Any, T.Any]', "y": 'Either[T.Any, T.Any]', "return": 'Result'}, closure={"Either": lambda: Either, "T": lambda: T, "Result": lambda: Result})  #42 (line in Coconut source)
        def finish(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #44 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #44 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #44 (line in Coconut source)
                            _coconut_match_check_0 = None  #44 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Left, 'Left', 1, ())  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    a = _coconut_match_set_name_a  #44 (line in Coconut source)

                    return _coconut_tail_call_of(Done)(left(a))  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #45 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #45 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #45 (line in Coconut source)
                            _coconut_match_check_0 = None  #45 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    a = _coconut_match_set_name_a  #45 (line in Coconut source)

                    return _coconut_tail_call_of(Done)(left(a))  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #46 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #46 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_6[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #46 (line in Coconut source)
                            _coconut_match_check_0 = None  #46 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    b = _coconut_match_set_name_b  #46 (line in Coconut source)
                    c = _coconut_match_set_name_c  #46 (line in Coconut source)

                    return _coconut_tail_call_of(Done)(right((b, c)))  #46 (line in Coconut source)


            if not _coconut_match_check_0:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def finish', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #42 (line in Coconut source)




    @_coconut_tco  #48 (line in Coconut source)
    def go(xs: T.Any, ys: T.Any) -> GenHaxl:  #48 (line in Coconut source)
        return _coconut_tail_call_of(GenHaxl)(lambda e: Enter(e, xs, _coconut_partial(afterX, e, ys)))  #48 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "GenHaxl": lambda: GenHaxl})  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def afterX(e: Env, ys: T.Any, result: Result) -> T.Any:  #50 (line in Coconut source)
        _coconut_case_match_to_0 = result  #51 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #52 (line in Coconut source)
        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #52 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #52 (line in Coconut source)
            x = _coconut.unmatched  #52 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #52 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Done, 'Done', 1)  # type: _coconut_matched_fields  #52 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #52 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8[0]  #52 (line in Coconut source)
                _coconut_case_match_check_0 = True  #52 (line in Coconut source)
        if _coconut_case_match_check_0:  #52 (line in Coconut source)
            x = _coconut_match_set_name_x  #52 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #52 (line in Coconut source)
            x_ = first(x)  #53 (line in Coconut source)
            if (isinstance)(x_, Left):  #55 (line in Coconut source)
                return _coconut_tail_call_of(finish)(x_, x_)  #55 (line in Coconut source)
            return _coconut_tail_call_of(Enter)(e, ys, _coconut_partial(onlyY, x_))  #55 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut.unmatched  #57 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut.unmatched  #57 (line in Coconut source)
                ivar = _coconut.unmatched  #57 (line in Coconut source)
                cont = _coconut.unmatched  #57 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Blocked if TYPE_CHECKING or _coconut_type(Blocked) is _coconut_type else _coconut_checkable(Blocked)):  #57 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                if _coconut_match_temp_9 is not None:  #57 (line in Coconut source)
                    _coconut_match_set_name_ivar = _coconut_match_temp_9[0]  #57 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_9[1]  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_case_match_check_0:  #57 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #57 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #57 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
                return _coconut_tail_call_of(Enter)(e, ys, _coconut_partial(afterBoth, e, ivar, cont))  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked))  #59 (line in Coconut source)
            return result  #60 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterX, None, lambda: {"Env": lambda: Env, "T": lambda: T, "Result": lambda: Result})  #50 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def onlyY(x: Either[T.Any, T.Any], result: Result) -> Result:  #62 (line in Coconut source)
        _coconut_case_match_to_1 = result  #63 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #64 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #64 (line in Coconut source)
            y = _coconut.unmatched  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #64 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, Done, 'Done', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_10[0]  #64 (line in Coconut source)
                _coconut_case_match_check_1 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_1:  #64 (line in Coconut source)
            y = _coconut_match_set_name_y  #64 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #64 (line in Coconut source)
            return _coconut_tail_call_of(finish)(x, second(y))  #65 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #66 (line in Coconut source)
                _coconut_match_set_name_ivar = _coconut.unmatched  #66 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut.unmatched  #66 (line in Coconut source)
                ivar = _coconut.unmatched  #66 (line in Coconut source)
                cont = _coconut.unmatched  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Blocked if TYPE_CHECKING or _coconut_type(Blocked) is _coconut_type else _coconut_checkable(Blocked)):  #66 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_1, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                if _coconut_match_temp_11 is not None:  #66 (line in Coconut source)
                    _coconut_match_set_name_ivar = _coconut_match_temp_11[0]  #66 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_11[1]  #66 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_case_match_check_1:  #66 (line in Coconut source)
                ivar = _coconut_match_set_name_ivar  #66 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #66 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #66 (line in Coconut source)
                return _coconut_tail_call_of(Blocked)(  #67 (line in Coconut source)
                    ivar, cont.__bind__(lambda y: GenHaxl(lambda _: finish(x, second(y)))))  #68 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked))  #70 (line in Coconut source)
            return result  #71 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(onlyY, None, lambda: {"Either": lambda: Either, "T": lambda: T, "Result": lambda: Result})  #62 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def afterBoth(e: Env, ivar: IVar[T.Any], cont: GenHaxl, result: Result) -> Result:  #73 (line in Coconut source)
        _coconut_case_match_to_2 = result  #74 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #75 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #75 (line in Coconut source)
            y = _coconut.unmatched  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #75 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, Done, 'Done', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #75 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_12[0]  #75 (line in Coconut source)
                _coconut_case_match_check_2 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_2:  #75 (line in Coconut source)
            y = _coconut_match_set_name_y  #75 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #75 (line in Coconut source)
            y_ = second(y)  #76 (line in Coconut source)
            if (isinstance)(y_, Left):  #77 (line in Coconut source)
                return _coconut_tail_call_of(finish)(y_, y_)  #77 (line in Coconut source)
            return _coconut_tail_call_of(Blocked)(  #77 (line in Coconut source)
                ivar, cont.__bind__(lambda x: GenHaxl(lambda _: finish(first(x), y_))))  #78 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #80 (line in Coconut source)
                _coconut_match_set_name_ivar2 = _coconut.unmatched  #80 (line in Coconut source)
                _coconut_match_set_name_cont2 = _coconut.unmatched  #80 (line in Coconut source)
                ivar2 = _coconut.unmatched  #80 (line in Coconut source)
                cont2 = _coconut.unmatched  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Blocked if TYPE_CHECKING or _coconut_type(Blocked) is _coconut_type else _coconut_checkable(Blocked)):  #80 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, Blocked, 'Blocked', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #80 (line in Coconut source)
                    _coconut_match_set_name_ivar2 = _coconut_match_temp_13[0]  #80 (line in Coconut source)
                    _coconut_match_set_name_cont2 = _coconut_match_temp_13[1]  #80 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_2:  #80 (line in Coconut source)
                ivar2 = _coconut_match_set_name_ivar2  #80 (line in Coconut source)
                cont2 = _coconut_match_set_name_cont2  #80 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #80 (line in Coconut source)
                # (whichever is filled first makes it go on)
                either: IVar[T.Any] = IVar()  #82 (line in Coconut source)
                addJob(e, nullHaxl, either, ivar)  #83 (line in Coconut source)
                addJob(e, nullHaxl, either, ivar2)  #84 (line in Coconut source)
                return _coconut_tail_call_of(Blocked)(either, go(cont, cont2))  #85 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Done, 1)[0] or Done, _coconut.unhandled_data_type(Blocked, 2)[0] or Blocked))  #86 (line in Coconut source)
            return result  #87 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(afterBoth, None, lambda: {"Env": lambda: Env, "IVar": lambda: IVar, "T": lambda: T, "GenHaxl": lambda: GenHaxl, "Result": lambda: Result})  #73 (line in Coconut source)


    return _coconut_tail_call_of(go)(xs, ys)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selecting)  #32 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def pOr(xs: T.Any, ys: T.Any) -> GenHaxl[T.Any, T.Any, bool]:  #92 (line in Coconut source)
    """
    pOr :: GenHaxl u w Bool -> GenHaxl u w Bool -> GenHaxl u w Bool
    -- (||), where both are run at the same time, so either one can be what
    --  makes it True (so if the other throws an exception, that may be thrown, or not)
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(_selecting)(_coconut_partial(_leftIf, True), _coconut_partial(_leftIf, True), const(True), const(False), xs, ys)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pOr)  #92 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def pAnd(xs: T.Any, ys: T.Any) -> GenHaxl[T.Any, T.Any, bool]:  #101 (line in Coconut source)
    """
    pAnd :: GenHaxl u w Bool -> GenHaxl u w Bool -> GenHaxl u w Bool
    -- (&&), where both are run at the same time
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_selecting)(_coconut_partial(_leftIf, False), _coconut_partial(_leftIf, False), const(False), const(True), xs, ys)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAnd)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _leftIf(stopping: bool, x: bool) -> Either[T.Any, T.Any]:  #109 (line in Coconut source)
    if x == stopping:  #110 (line in Coconut source)
        return _coconut_tail_call_of(Left)(())  #110 (line in Coconut source)
    return _coconut_tail_call_of(Right)(())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leftIf)  #109 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def unsafeChooseFirst(  #113 (line in Coconut source)
    xs: T.Any,  #114 (line in Coconut source)
    ys: T.Any  #115 (line in Coconut source)
    ) -> GenHaxl[T.Any, T.Any, Either[T.Any, T.Any]]:  #116 (line in Coconut source)
    """
    unsafeChooseFirst :: GenHaxl u w a -> GenHaxl u w b -> GenHaxl u w (Either a b)
    -- whichever is done first, so it can be different every time
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_selecting)(_coconut_forward_compose(Left, Left), _coconut_forward_compose(Right, Left), ident, _neither, xs, ys)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeChooseFirst)  #113 (line in Coconut source)


def _neither(_: T.Any) -> T.NoReturn:  #124 (line in Coconut source)
    raise CriticalError("unsafeChooseFirst: We should never have a 'Right ()'")  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_neither)  #124 (line in Coconut source)


__all__ = [  #128 (line in Coconut source)
    "biselect",  #129 (line in Coconut source)
    "pOr",  #130 (line in Coconut source)
    "pAnd",  #131 (line in Coconut source)
    "unsafeChooseFirst"]  #132 (line in Coconut source)
