#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91f57d94

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/FRP/Yampa/Event.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
FRP.Yampa.Event: things that happen, at one moment.

An Event(x) is there only when it happens, and NoEvent() is there the rest of
the time. MaybeEvent is the type of both (Haskell's is called Event too).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude import maybe  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.util import deriving  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_MaybeEvent: 'MaybeEvent[_coconut.typing.Any]'  #15 (line in Coconut source)
class _coconut_union_MaybeEvent(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    data Event a = NoEvent | Event a
    -- like Maybe: a Functor, a Monad, and an Alternative
    """  #19 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_MaybeEvent[_coconut.typing.Any]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaybeEvent[_coconut.typing.Any]]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('NoEvent', 'Event')  #15 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> MaybeEvent[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #24 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            if TYPE_CHECKING:  #24 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
                if TYPE_CHECKING:  #26 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #26 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #26 (line in Coconut source)
                    x = _coconut_sentinel  #26 (line in Coconut source)
                    func = _coconut_sentinel  #26 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Event):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Event, 'Event', 1)  #26 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #26 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    x = _coconut_match_set_name_x  #26 (line in Coconut source)
                    func = _coconut_match_set_name_func  #26 (line in Coconut source)

                    return Event(func(x))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
                if TYPE_CHECKING:  #27 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #27 (line in Coconut source)
                    e = _coconut_sentinel  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #27 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    e = _coconut_match_set_name_e  #27 (line in Coconut source)

                    return e  #27 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]:', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    @staticmethod  #29 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> MaybeEvent[_coconut_typevar_B_1]:  #30 (line in Coconut source)
        return Event(x)  #30 (line in Coconut source)


    if TYPE_CHECKING:  #32 (line in Coconut source)
        @_coconut_tco  #32 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], other: MaybeEvent[T.Any]) -> MaybeEvent[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        @_coconut_tco  #32 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'MaybeEvent[T.Any]', "return": 'MaybeEvent[T.Any]'}, classdict=_coconut.locals())  #33 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_1:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #34 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #34 (line in Coconut source)
                    func = _coconut_sentinel  #34 (line in Coconut source)
                    other = _coconut_sentinel  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Event):  #34 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Event, 'Event', 1)  #34 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_4  #34 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_5[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_1 = True  #34 (line in Coconut source)
                if _coconut_match_check_1:  #34 (line in Coconut source)
                    func = _coconut_match_set_name_func  #34 (line in Coconut source)
                    other = _coconut_match_set_name_other  #34 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(func)  #34 (line in Coconut source)

            if not _coconut_match_check_1:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #35 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #35 (line in Coconut source)
                    e = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #35 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_1 = True  #35 (line in Coconut source)
                if _coconut_match_check_1:  #35 (line in Coconut source)
                    e = _coconut_match_set_name_e  #35 (line in Coconut source)

                    return e  #35 (line in Coconut source)


            if _coconut_match_check_1 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    if TYPE_CHECKING:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], MaybeEvent[_coconut_typevar_B_2]]) -> MaybeEvent[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #37 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        @_coconut_tco  #37 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #38 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #37 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #37 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #37 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #37 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #37 (line in Coconut source)
            if TYPE_CHECKING:  #37 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #37 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #37 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #37 (line in Coconut source)
            if not _coconut_match_check_2:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #39 (line in Coconut source)
                    x = _coconut_sentinel  #39 (line in Coconut source)
                    func = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Event):  #39 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Event, 'Event', 1)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #39 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_2 = True  #39 (line in Coconut source)
                if _coconut_match_check_2:  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #39 (line in Coconut source)

            if not _coconut_match_check_2:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #40 (line in Coconut source)
                    e = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_2 = True  #40 (line in Coconut source)
                if _coconut_match_check_2:  #40 (line in Coconut source)
                    e = _coconut_match_set_name_e  #40 (line in Coconut source)

                    return e  #40 (line in Coconut source)


            if _coconut_match_check_2 is False:  #37 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]:', _coconut_match_args, _coconut_match_kwargs)  #37 (line in Coconut source)




    @staticmethod  #42 (line in Coconut source)
    def __fail__(_: str) -> MaybeEvent[T.Any]:  #43 (line in Coconut source)
        return NoEvent()  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __empty__() -> MaybeEvent[T.Any]:  #46 (line in Coconut source)
        return NoEvent()  #46 (line in Coconut source)


    if TYPE_CHECKING:  #48 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], other: MaybeEvent[_coconut_typevar_B_3]) -> MaybeEvent[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #48 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #48 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_3:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #50 (line in Coconut source)
                    other = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, NoEvent):  #50 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, NoEvent, 'NoEvent', 0)  #50 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_10  #50 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_3 = True  #50 (line in Coconut source)
                if _coconut_match_check_3:  #50 (line in Coconut source)
                    other = _coconut_match_set_name_other  #50 (line in Coconut source)

                    return other  #50 (line in Coconut source)

            if not _coconut_match_check_3:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_sentinel  #51 (line in Coconut source)
                    e = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_3 = True  #51 (line in Coconut source)
                if _coconut_match_check_3:  #51 (line in Coconut source)
                    e = _coconut_match_set_name_e  #51 (line in Coconut source)

                    return e  #51 (line in Coconut source)



            if _coconut_match_check_3 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[B]:', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
_coconut.class_named(_coconut_py_str('MaybeEvent'))(_coconut_union_MaybeEvent)  #15 (line in Coconut source)
class NoEvent(_coconut_union_MaybeEvent[_coconut_typevar_A_0], _coconut.collections.namedtuple("NoEvent", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('x',)  #21 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.NamedTuple("Event", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Event(_coconut_union_MaybeEvent[_coconut_typevar_A_0], _coconut_data_fields_Event[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('x',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        x: _coconut_typevar_A_0  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #21 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    MaybeEvent = _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]]  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_MaybeEvent.__union_variants__ = (NoEvent, Event)  #15 (line in Coconut source)
    _coconut_union_MaybeEvent.__union__ = _coconut_union_MaybeEvent  #15 (line in Coconut source)
    MaybeEvent = _coconut_union_MaybeEvent  #15 (line in Coconut source)

deriving("Ord", "Read")(MaybeEvent)  #54 (line in Coconut source)

#: noEvent :: Event a
noEvent: MaybeEvent[T.Any] = NoEvent()  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #60 (line in Coconut source)

def noEventFst(pair: (_coconut.typing.Tuple[MaybeEvent[_coconut_typevar_A_1], _coconut_typevar_B_4])) -> (_coconut.typing.Tuple[MaybeEvent[T.Any], _coconut_typevar_B_4]):  #60 (line in Coconut source)
    """
    noEventFst :: (Event a, b) -> (Event c, b)
    """  #63 (line in Coconut source)
    return (noEvent, pair[1])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noEventFst)  #60 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #67 (line in Coconut source)

def noEventSnd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_2, MaybeEvent[_coconut_typevar_B_5]])) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, MaybeEvent[T.Any]]):  #67 (line in Coconut source)
    """
    noEventSnd :: (a, Event b) -> (a, Event c)
    """  #70 (line in Coconut source)
    return (pair[0], noEvent)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noEventSnd)  #67 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #74 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def event(default: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_B_6], _coconut_typevar_A_3], e: MaybeEvent[_coconut_typevar_B_6]) -> _coconut_typevar_A_3:  #74 (line in Coconut source)
        """
    event :: a -> (b -> a) -> Event b -> a
    -- like maybe
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(default: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_B_6], _coconut_typevar_A_3], e: MaybeEvent[_coconut_typevar_B_6]) -> None:  #74 (line in Coconut source)
        if _coconut.isinstance(e, Event) or _coconut.isinstance(e, NoEvent):  #74 (line in Coconut source)
            pass  #74 (line in Coconut source)
        else:  #74 (line in Coconut source)
            _coconut.match_must_be_total(e)  #74 (line in Coconut source)

else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('3 default, func, e')  #78 (line in Coconut source)
    def event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    event :: a -> (b -> a) -> Event b -> a
    -- like maybe
    """  #74 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        if TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #74 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_4:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                func = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #80 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Event):  #80 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Event, 'Event', 1)  #80 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_4 = True  #80 (line in Coconut source)
            if _coconut_match_check_4:  #80 (line in Coconut source)
                func = _coconut_match_set_name_func  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #80 (line in Coconut source)

        if not _coconut_match_check_4:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #81 (line in Coconut source)
                default = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, NoEvent):  #81 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, NoEvent, 'NoEvent', 0)  #81 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_4 = True  #81 (line in Coconut source)
            if _coconut_match_check_4:  #81 (line in Coconut source)
                default = _coconut_match_set_name_default  #81 (line in Coconut source)

                return default  #81 (line in Coconut source)



        if _coconut_match_check_4 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def event[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




if TYPE_CHECKING:  #84 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #84 (line in Coconut source)
    def fromEvent(e: MaybeEvent[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #84 (line in Coconut source)
        """
    fromEvent :: Event a -> a
    """  #84 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #84 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(e: MaybeEvent[_coconut_typevar_A_4]) -> None:  #84 (line in Coconut source)
        if _coconut.isinstance(e, Event) or _coconut.isinstance(e, NoEvent):  #84 (line in Coconut source)
            pass  #84 (line in Coconut source)
        else:  #84 (line in Coconut source)
            _coconut.match_must_be_total(e)  #84 (line in Coconut source)

else:  #84 (line in Coconut source)
    @_coconut_match_params('1 e')  #84 (line in Coconut source)
    def fromEvent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    fromEvent :: Event a -> a
    """  #84 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #84 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_5:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
                x = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Event):  #89 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Event, 'Event', 1)  #89 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_5 = True  #89 (line in Coconut source)
            if _coconut_match_check_5:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)

                return x  #89 (line in Coconut source)

        if not _coconut_match_check_5:  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, NoEvent):  #90 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, NoEvent, 'NoEvent', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_5 = True  #90 (line in Coconut source)
            if _coconut_match_check_5:  #90 (line in Coconut source)

                raise ValueError("fromEvent: Not an event.")  #91 (line in Coconut source)



        if _coconut_match_check_5 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEvent[A]:', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




def isEvent(e: MaybeEvent[T.Any]) -> bool:  #94 (line in Coconut source)
    """
    isEvent :: Event a -> Bool
    """  #97 (line in Coconut source)
    return (isinstance)(e, Event)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEvent)  #94 (line in Coconut source)


def isNoEvent(e: MaybeEvent[T.Any]) -> bool:  #101 (line in Coconut source)
    """
    isNoEvent :: Event a -> Bool
    """  #104 (line in Coconut source)
    return not isEvent(e)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNoEvent)  #101 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def tag(e: MaybeEvent[T.Any], x: _coconut_typevar_B_7) -> MaybeEvent[_coconut_typevar_B_7]:  #108 (line in Coconut source)
    """
    tag :: Event a -> b -> Event b
    -- with x in it instead
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(e.__fmap__)(const(x))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag)  #108 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def tagWith(x: _coconut_typevar_B_8, e: MaybeEvent[T.Any]) -> MaybeEvent[_coconut_typevar_B_8]:  #116 (line in Coconut source)
    """
    tagWith :: b -> Event a -> Event b
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(tag)(e, x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagWith)  #116 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def attach(e: MaybeEvent[_coconut_typevar_A_5], y: _coconut_typevar_B_9) -> MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_9])]:  #123 (line in Coconut source)
    """
    attach :: Event a -> b -> Event (a, b)
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(e.__fmap__)(lambda x: (x, y))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attach)  #123 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def lMerge(e1: MaybeEvent[_coconut_typevar_A_6], e2: MaybeEvent[_coconut_typevar_B_10]) -> MaybeEvent[_coconut.typing.Union[_coconut_typevar_A_6, _coconut_typevar_B_10]]:  #130 (line in Coconut source)
    """
    lMerge :: Event a -> Event a -> Event a
    -- the left one, if both happen
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(e1.__alt__)(e2)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lMerge)  #130 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #138 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def rMerge(e1: MaybeEvent[_coconut_typevar_A_7], e2: MaybeEvent[_coconut_typevar_B_11]) -> MaybeEvent[_coconut.typing.Union[_coconut_typevar_A_7, _coconut_typevar_B_11]]:  #138 (line in Coconut source)
    """
    rMerge :: Event a -> Event a -> Event a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(e2.__alt__)(e1)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rMerge)  #138 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def merge(e1: MaybeEvent[_coconut_typevar_A_8], e2: MaybeEvent[_coconut_typevar_A_8]) -> MaybeEvent[_coconut_typevar_A_8]:  #145 (line in Coconut source)
    """
    merge :: Event a -> Event a -> Event a
    -- which can't both happen
    """  #149 (line in Coconut source)

    def both(_: _coconut_typevar_A_8, _y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #151 (line in Coconut source)
        raise ValueError("merge: Simultaneous event occurrence.")  #152 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut_typevar_A_8": lambda: _coconut_typevar_A_8})  #151 (line in Coconut source)


    return _coconut_tail_call_of(mergeBy)(both, e1, e2)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #145 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def mergeBy(resolve: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_A_9], _coconut_typevar_A_9], e1: MaybeEvent[_coconut_typevar_A_9], e2: MaybeEvent[_coconut_typevar_A_9]) -> MaybeEvent[_coconut_typevar_A_9]:  #157 (line in Coconut source)
    """
    mergeBy :: (a -> a -> a) -> Event a -> Event a -> Event a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(mapMerge)(ident, ident, resolve, e1, e2)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #157 (line in Coconut source)


if TYPE_CHECKING:  #164 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #164 (line in Coconut source)
    _coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #164 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #164 (line in Coconut source)
    def mapMerge(left: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_0], right: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_0], both: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_12], _coconut_typevar_C_0], e1: MaybeEvent[_coconut_typevar_A_10], e2: MaybeEvent[_coconut_typevar_B_12]) -> MaybeEvent[_coconut_typevar_C_0]:  #164 (line in Coconut source)
        """
    mapMerge :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- a function for each way that they can happen
    """  #164 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #164 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(left: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_0], right: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_0], both: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_12], _coconut_typevar_C_0], e1: MaybeEvent[_coconut_typevar_A_10], e2: MaybeEvent[_coconut_typevar_B_12]) -> None:  #164 (line in Coconut source)
        if _coconut.isinstance(e1, Event):  #164 (line in Coconut source)
            if _coconut.isinstance(e2, Event) or _coconut.isinstance(e2, NoEvent):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(e2)  #164 (line in Coconut source)
        elif _coconut.isinstance(e1, NoEvent):  #164 (line in Coconut source)
            _coconut.match_unhandled(e1)  #164 (line in Coconut source)
            if _coconut.isinstance(e2, Event) or _coconut.isinstance(e2, NoEvent):  #164 (line in Coconut source)
                pass  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                _coconut.match_must_be_total(e2)  #164 (line in Coconut source)
        else:  #164 (line in Coconut source)
            _coconut.match_must_be_total(e1)  #164 (line in Coconut source)

else:  #164 (line in Coconut source)
    @_coconut_match_params('5 left, right, both, e1, e2')  #164 (line in Coconut source)
    def mapMerge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #164 (line in Coconut source)
        """
    mapMerge :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- a function for each way that they can happen
    """  #164 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #164 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #164 (line in Coconut source)

        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #164 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #164 (line in Coconut source)
        if not _coconut_match_check_6:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_set_name_both = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #170 (line in Coconut source)
                both = _coconut_sentinel  #170 (line in Coconut source)
                x = _coconut_sentinel  #170 (line in Coconut source)
                y = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("both" not in _coconut_match_kwargs):  #170 (line in Coconut source)
                _coconut_match_set_name_both = _coconut_match_args[2]  #170 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[3]  #170 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[4]  #170 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, Event)) and (_coconut.isinstance(_coconut_match_temp_21, Event)):  #170 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Event, 'Event', 1)  #170 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Event, 'Event', 1)  #170 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #170 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #170 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_6 = True  #170 (line in Coconut source)
            if _coconut_match_check_6:  #170 (line in Coconut source)
                both = _coconut_match_set_name_both  #170 (line in Coconut source)
                x = _coconut_match_set_name_x  #170 (line in Coconut source)
                y = _coconut_match_set_name_y  #170 (line in Coconut source)

                return Event(both(x, y))  #170 (line in Coconut source)

        if not _coconut_match_check_6:  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #171 (line in Coconut source)
                left = _coconut_sentinel  #171 (line in Coconut source)
                x = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("left" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3]  #171 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4]  #171 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, Event)) and (_coconut.isinstance(_coconut_match_temp_25, NoEvent)):  #171 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Event, 'Event', 1)  #171 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, NoEvent, 'NoEvent', 0)  #171 (line in Coconut source)
                    if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_6 = True  #171 (line in Coconut source)
            if _coconut_match_check_6:  #171 (line in Coconut source)
                left = _coconut_match_set_name_left  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)

                return Event(left(x))  #171 (line in Coconut source)

        if not _coconut_match_check_6:  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #172 (line in Coconut source)
                right = _coconut_sentinel  #172 (line in Coconut source)
                y = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("right" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_match_args[1]  #172 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3]  #172 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[4]  #172 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, NoEvent)) and (_coconut.isinstance(_coconut_match_temp_29, Event)):  #172 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, NoEvent, 'NoEvent', 0)  #172 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, Event, 'Event', 1)  #172 (line in Coconut source)
                    if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #172 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_31[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_6 = True  #172 (line in Coconut source)
            if _coconut_match_check_6:  #172 (line in Coconut source)
                right = _coconut_match_set_name_right  #172 (line in Coconut source)
                y = _coconut_match_set_name_y  #172 (line in Coconut source)

                return Event(right(y))  #172 (line in Coconut source)

        if not _coconut_match_check_6:  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
            if _coconut_match_args_len == 5:  #173 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3]  #173 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[4]  #173 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, NoEvent)) and (_coconut.isinstance(_coconut_match_temp_33, NoEvent)):  #173 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, NoEvent, 'NoEvent', 0)  #173 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, NoEvent, 'NoEvent', 0)  #173 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_6 = True  #173 (line in Coconut source)
            if _coconut_match_check_6:  #173 (line in Coconut source)

                return noEvent  #173 (line in Coconut source)



        if _coconut_match_check_6 is False:  #164 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapMerge[A, B, C]:', _coconut_match_args, _coconut_match_kwargs)  #164 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #176 (line in Coconut source)

def mergeEvents(es: _coconut.typing.Iterable[MaybeEvent[_coconut_typevar_A_11]]) -> MaybeEvent[_coconut_typevar_A_11]:  #176 (line in Coconut source)
    """
    mergeEvents :: [Event a] -> Event a
    -- the first one that happens
    """  #180 (line in Coconut source)
    return next(filter(isEvent, es), noEvent)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeEvents)  #176 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #184 (line in Coconut source)

def catEvents(es: _coconut.typing.Iterable[MaybeEvent[_coconut_typevar_A_12]]) -> MaybeEvent[T.List[_coconut_typevar_A_12]]:  #184 (line in Coconut source)
    """
    catEvents :: [Event a] -> Event [a]
    """  #187 (line in Coconut source)
    _coconut_where_happening_0 = [fromEvent(e) for e in es if isEvent(e)]  #189 (line in Coconut source)


    return Event(_coconut_where_happening_0) if _coconut_where_happening_0 else noEvent  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(catEvents)  #184 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def joinE(e1: MaybeEvent[_coconut_typevar_A_13], e2: MaybeEvent[_coconut_typevar_B_13]) -> MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_13])]:  #192 (line in Coconut source)
    """
    joinE :: Event a -> Event b -> Event (a, b)
    -- when both happen
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(e1.__bind__)(lambda x: e2.__fmap__(lambda y: (x, y)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinE)  #192 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #200 (line in Coconut source)

def splitE(e: MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_B_14])]) -> (_coconut.typing.Tuple[MaybeEvent[_coconut_typevar_A_14], MaybeEvent[_coconut_typevar_B_14]]):  #200 (line in Coconut source)
    """
    splitE :: Event (a, b) -> (Event a, Event b)
    """  #203 (line in Coconut source)
    return (e.__fmap__(lambda p: p[0]), e.__fmap__(lambda p: p[1]))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitE)  #200 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def filterE(pred: _coconut.typing.Callable[[_coconut_typevar_A_15], bool], e: MaybeEvent[_coconut_typevar_A_15]) -> MaybeEvent[_coconut_typevar_A_15]:  #207 (line in Coconut source)
    """
    filterE :: (a -> Bool) -> Event a -> Event a
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(e.__bind__)(lambda x: e if pred(x) else noEvent)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #207 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #214 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def mapFilterE(func: _coconut.typing.Callable[[_coconut_typevar_A_16], Maybe[_coconut_typevar_B_15]], e: MaybeEvent[_coconut_typevar_A_16]) -> MaybeEvent[_coconut_typevar_B_15]:  #214 (line in Coconut source)
    """
    mapFilterE :: (a -> Maybe b) -> Event a -> Event b
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(e.__bind__)(lambda x: maybeToEvent(func(x)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFilterE)  #214 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #221 (line in Coconut source)

def gate(e: MaybeEvent[_coconut_typevar_A_17], open_: bool) -> MaybeEvent[_coconut_typevar_A_17]:  #221 (line in Coconut source)
    """
    gate :: Event a -> Bool -> Event a
    -- only while the gate is open
    """  #225 (line in Coconut source)
    return e if open_ else noEvent  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gate)  #221 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def maybeToEvent(m: Maybe[_coconut_typevar_A_18]) -> MaybeEvent[_coconut_typevar_A_18]:  #229 (line in Coconut source)
    """
    maybeToEvent :: Maybe a -> Event a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(noEvent, lambda x: Event(x), m)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToEvent)  #229 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "MaybeEvent",  #237 (line in Coconut source)
    "NoEvent",  #238 (line in Coconut source)
    "Event",  #239 (line in Coconut source)
    "noEvent",  #240 (line in Coconut source)
    "noEventFst",  #241 (line in Coconut source)
    "noEventSnd",  #242 (line in Coconut source)
    "event",  #243 (line in Coconut source)
    "fromEvent",  #244 (line in Coconut source)
    "isEvent",  #245 (line in Coconut source)
    "isNoEvent",  #246 (line in Coconut source)
    "tag",  #247 (line in Coconut source)
    "tagWith",  #248 (line in Coconut source)
    "attach",  #249 (line in Coconut source)
    "lMerge",  #250 (line in Coconut source)
    "rMerge",  #251 (line in Coconut source)
    "merge",  #252 (line in Coconut source)
    "mergeBy",  #253 (line in Coconut source)
    "mapMerge",  #254 (line in Coconut source)
    "mergeEvents",  #255 (line in Coconut source)
    "catEvents",  #256 (line in Coconut source)
    "joinE",  #257 (line in Coconut source)
    "splitE",  #258 (line in Coconut source)
    "filterE",  #259 (line in Coconut source)
    "mapFilterE",  #260 (line in Coconut source)
    "gate",  #261 (line in Coconut source)
    "maybeToEvent"]  #262 (line in Coconut source)
