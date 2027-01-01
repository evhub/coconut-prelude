#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa35dbe80

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude import fst  #10 (line in Coconut source)
from prelude import maybe  #10 (line in Coconut source)
from prelude import Maybe  #10 (line in Coconut source)
from prelude import snd  #10 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_MaybeEvent: 'MaybeEvent[_coconut.typing.Any]'  #16 (line in Coconut source)
@deriving(Ord, Read)  #15 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MaybeEvent'))  #16 (line in Coconut source)
class _coconut_union_MaybeEvent(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Event a = NoEvent | Event a
    -- like Maybe: a Functor, a Monad, and an Alternative
    """  #20 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_MaybeEvent[_coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaybeEvent[_coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('NoEvent', 'Event')  #16 (line in Coconut source)

    if TYPE_CHECKING:  #25 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> MaybeEvent[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)

            if _coconut.isinstance(self, Event):  #27 (line in Coconut source)
                x = self.x  #27 (line in Coconut source)
                return Event(func(x))  #27 (line in Coconut source)
            return NoEvent()  #28 (line in Coconut source)

    else:  #25 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #25 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Event):  #27 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Event, 'Event', 1)  #27 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #27 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    func = _coconut_match_set_name_func  #27 (line in Coconut source)

                    return Event(func(x))  #27 (line in Coconut source)

            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 2:  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)

                    return NoEvent()  #28 (line in Coconut source)


            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> MaybeEvent[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return Event(x)  #31 (line in Coconut source)


    if TYPE_CHECKING:  #33 (line in Coconut source)
        @_coconut_tco  #33 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], other: MaybeEvent[T.Any]) -> MaybeEvent[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            if _coconut.isinstance(self, Event):  # type: ignore  #35 (line in Coconut source)
                func = self.x  # type: ignore  #35 (line in Coconut source)
                return other.__fmap__(func)  # type: ignore  #35 (line in Coconut source)
            return NoEvent()  #36 (line in Coconut source)

    else:  #33 (line in Coconut source)
        @_coconut_tco  #33 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'MaybeEvent[T.Any]', "return": 'MaybeEvent[T.Any]'}, classdict=_coconut.locals())  #33 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_1:  # type: ignore  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  # type: ignore  #35 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  # type: ignore  #35 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  # type: ignore  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Event):  # type: ignore  #35 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Event, 'Event', 1)  # type: ignore  #35 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_4  # type: ignore  #35 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  # type: ignore  #35 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_5[0]  # type: ignore  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #35 (line in Coconut source)
                                _coconut_match_check_1 = True  # type: ignore  #35 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #35 (line in Coconut source)
                    func = _coconut_match_set_name_func  # type: ignore  #35 (line in Coconut source)
                    other = _coconut_match_set_name_other  # type: ignore  #35 (line in Coconut source)

                    return _coconut_tail_call_of(other.__fmap__)(func)  # type: ignore  #35 (line in Coconut source)

            if not _coconut_match_check_1:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_1 = True  #36 (line in Coconut source)
                if _coconut_match_check_1:  #36 (line in Coconut source)

                    return NoEvent()  #36 (line in Coconut source)


            if _coconut_match_check_1 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if TYPE_CHECKING:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], MaybeEvent[_coconut_typevar_B_2]]) -> MaybeEvent[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            if _coconut.isinstance(self, Event):  #40 (line in Coconut source)
                x = self.x  #40 (line in Coconut source)
                return func(x)  #40 (line in Coconut source)
            return NoEvent()  #41 (line in Coconut source)

    else:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #38 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
            if not _coconut_match_check_2:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Event):  #40 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Event, 'Event', 1)  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7  #40 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_8[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_2 = True  #40 (line in Coconut source)
                if _coconut_match_check_2:  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  #40 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #40 (line in Coconut source)

            if not _coconut_match_check_2:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_2 = True  #41 (line in Coconut source)
                if _coconut_match_check_2:  #41 (line in Coconut source)

                    return NoEvent()  #41 (line in Coconut source)


            if _coconut_match_check_2 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    @staticmethod  #43 (line in Coconut source)
    def __fail__(_: str) -> MaybeEvent[T.Any]:  #44 (line in Coconut source)
        return NoEvent()  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __empty__() -> MaybeEvent[T.Any]:  #47 (line in Coconut source)
        return NoEvent()  #47 (line in Coconut source)


    if TYPE_CHECKING:  #49 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]], other: MaybeEvent[_coconut_typevar_B_3]) -> MaybeEvent[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            if _coconut.isinstance(self, NoEvent):  #51 (line in Coconut source)
                return other  #51 (line in Coconut source)
            e = self  #52 (line in Coconut source)
            return e  #52 (line in Coconut source)


    #: noEvent :: Event a
    else:  #49 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #49 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
            if not _coconut_match_check_3:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, NoEvent):  #51 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, NoEvent, 'NoEvent', 0)  #51 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_10  #51 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_3 = True  #51 (line in Coconut source)
                if _coconut_match_check_3:  #51 (line in Coconut source)
                    other = _coconut_match_set_name_other  #51 (line in Coconut source)

                    return other  #51 (line in Coconut source)

            if not _coconut_match_check_3:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_3 = True  #52 (line in Coconut source)
                if _coconut_match_check_3:  #52 (line in Coconut source)
                    e = _coconut_match_set_name_e  #52 (line in Coconut source)

                    return e  #52 (line in Coconut source)




            if _coconut_match_check_3 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[B]', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
class NoEvent(_coconut_union_MaybeEvent[_coconut_typevar_A_0], _coconut.collections.namedtuple("NoEvent", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('x',)  #22 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Event(_coconut.NamedTuple("Event", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Event(_coconut_union_MaybeEvent[_coconut_typevar_A_0], _coconut_data_fields_Event[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x',)  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: _coconut_typevar_A_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #22 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    MaybeEvent: _coconut.typing.TypeAlias = _coconut.typing.Union[NoEvent[_coconut_typevar_A_0], Event[_coconut_typevar_A_0]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_MaybeEvent.__union_variants__ = (NoEvent, Event)  #16 (line in Coconut source)
    _coconut_union_MaybeEvent.__union__ = _coconut_union_MaybeEvent  #16 (line in Coconut source)
    MaybeEvent = _coconut_union_MaybeEvent  #16 (line in Coconut source)

noEvent: MaybeEvent[T.Any] = NoEvent()  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #59 (line in Coconut source)

def noEventFst(pair: (_coconut.typing.Tuple[MaybeEvent[_coconut_typevar_A_1], _coconut_typevar_B_4])) -> (_coconut.typing.Tuple[MaybeEvent[T.Any], _coconut_typevar_B_4]):  #59 (line in Coconut source)
    """
    noEventFst :: (Event a, b) -> (Event c, b)
    """  #62 (line in Coconut source)
    return (noEvent, pair[1])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noEventFst)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #66 (line in Coconut source)

def noEventSnd(pair: (_coconut.typing.Tuple[_coconut_typevar_A_2, MaybeEvent[_coconut_typevar_B_5]])) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, MaybeEvent[T.Any]]):  #66 (line in Coconut source)
    """
    noEventSnd :: (a, Event b) -> (a, Event c)
    """  #69 (line in Coconut source)
    return (pair[0], noEvent)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noEventSnd)  #66 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #73 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def event(default: _coconut_typevar_A_3, func: _coconut.typing.Callable[[_coconut_typevar_B_6], _coconut_typevar_A_3], e: MaybeEvent[_coconut_typevar_B_6]) -> _coconut_typevar_A_3:  #73 (line in Coconut source)
        """
    event :: a -> (b -> a) -> Event b -> a
    -- like maybe
    """  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(e, Event) or _coconut.isinstance(e, NoEvent):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(e)  #73 (line in Coconut source)
        if _coconut.isinstance(e, Event):  #79 (line in Coconut source)
            x = e.x  #79 (line in Coconut source)
            return func(x)  #79 (line in Coconut source)
        if _coconut.isinstance(e, NoEvent):  #80 (line in Coconut source)
            return default  #80 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('3 default, func, e')  #73 (line in Coconut source)
    def event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    event :: a -> (b -> a) -> Event b -> a
    -- like maybe
    """  #73 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_4:  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #79 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Event):  #79 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Event, 'Event', 1)  #79 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_4 = True  #79 (line in Coconut source)
            if _coconut_match_check_4:  #79 (line in Coconut source)
                func = _coconut_match_set_name_func  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #79 (line in Coconut source)

        if not _coconut_match_check_4:  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("default" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, NoEvent):  #80 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, NoEvent, 'NoEvent', 0)  #80 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_4 = True  #80 (line in Coconut source)
            if _coconut_match_check_4:  #80 (line in Coconut source)
                default = _coconut_match_set_name_default  #80 (line in Coconut source)

                return default  #80 (line in Coconut source)



        if _coconut_match_check_4 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def event[A, B]', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




if TYPE_CHECKING:  #83 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #83 (line in Coconut source)
    def fromEvent(e: MaybeEvent[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #83 (line in Coconut source)
        """
    fromEvent :: Event a -> a
    """  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(e, Event) or _coconut.isinstance(e, NoEvent):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(e)  #83 (line in Coconut source)
        if _coconut.isinstance(e, Event):  #88 (line in Coconut source)
            x = e.x  #88 (line in Coconut source)
            return x  #88 (line in Coconut source)
        if _coconut.isinstance(e, NoEvent):  #89 (line in Coconut source)
            raise ValueError("fromEvent: Not an event.")  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_match_params('1 e')  #83 (line in Coconut source)
    def fromEvent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    fromEvent :: Event a -> a
    """  #83 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_5:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Event):  #88 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Event, 'Event', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_5 = True  #88 (line in Coconut source)
            if _coconut_match_check_5:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)

                return x  #88 (line in Coconut source)

        if not _coconut_match_check_5:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, NoEvent):  #89 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, NoEvent, 'NoEvent', 0)  #89 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_5 = True  #89 (line in Coconut source)
            if _coconut_match_check_5:  #89 (line in Coconut source)

                raise ValueError("fromEvent: Not an event.")  #90 (line in Coconut source)



        if _coconut_match_check_5 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEvent[A]', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




def isEvent(e: MaybeEvent[T.Any]) -> bool:  #93 (line in Coconut source)
    """
    isEvent :: Event a -> Bool
    """  #96 (line in Coconut source)
    return (_coconut.isinstance)(e, Event)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEvent)  #93 (line in Coconut source)


def isNoEvent(e: MaybeEvent[T.Any]) -> bool:  #100 (line in Coconut source)
    """
    isNoEvent :: Event a -> Bool
    """  #103 (line in Coconut source)
    return not isEvent(e)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNoEvent)  #100 (line in Coconut source)


_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def tag(e: MaybeEvent[T.Any], x: _coconut_typevar_B_7) -> MaybeEvent[_coconut_typevar_B_7]:  #107 (line in Coconut source)
    """
    tag :: Event a -> b -> Event b
    -- with x in it instead
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(e.__fmap__)(const(x))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tag)  #107 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def tagWith(x: _coconut_typevar_B_8, e: MaybeEvent[T.Any]) -> MaybeEvent[_coconut_typevar_B_8]:  #115 (line in Coconut source)
    """
    tagWith :: b -> Event a -> Event b
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(tag)(e, x)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagWith)  #115 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def attach(e: MaybeEvent[_coconut_typevar_A_5], y: _coconut_typevar_B_9) -> MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_9])]:  #122 (line in Coconut source)
    """
    attach :: Event a -> b -> Event (a, b)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(e.__fmap__)(lambda x: (x, y))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attach)  #122 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def lMerge(e1: MaybeEvent[_coconut_typevar_A_6], e2: MaybeEvent[_coconut_typevar_B_10]) -> MaybeEvent[_coconut.Union[_coconut_typevar_A_6, _coconut_typevar_B_10]]:  #129 (line in Coconut source)
    """
    lMerge :: Event a -> Event a -> Event a
    -- the left one, if both happen
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(e1.__alt__)(e2)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lMerge)  #129 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def rMerge(e1: MaybeEvent[_coconut_typevar_A_7], e2: MaybeEvent[_coconut_typevar_B_11]) -> MaybeEvent[_coconut.Union[_coconut_typevar_A_7, _coconut_typevar_B_11]]:  #137 (line in Coconut source)
    """
    rMerge :: Event a -> Event a -> Event a
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(e2.__alt__)(e1)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rMerge)  #137 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def merge(e1: MaybeEvent[_coconut_typevar_A_8], e2: MaybeEvent[_coconut_typevar_A_8]) -> MaybeEvent[_coconut_typevar_A_8]:  #144 (line in Coconut source)
    """
    merge :: Event a -> Event a -> Event a
    -- which can't both happen
    """  #148 (line in Coconut source)

    def both(_: _coconut_typevar_A_8, _y: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #150 (line in Coconut source)
        raise ValueError("merge: Simultaneous event occurrence.")  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"_coconut_typevar_A_8": lambda: _coconut_typevar_A_8})  #150 (line in Coconut source)


    return _coconut_tail_call_of(mergeBy)(both, e1, e2)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #144 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def mergeBy(  #156 (line in Coconut source)
    resolve: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_A_9], _coconut_typevar_A_9],  #157 (line in Coconut source)
    e1: MaybeEvent[_coconut_typevar_A_9],  #158 (line in Coconut source)
    e2: MaybeEvent[_coconut_typevar_A_9]  #159 (line in Coconut source)
    ) -> MaybeEvent[_coconut_typevar_A_9]:  #160 (line in Coconut source)
    """
    mergeBy :: (a -> a -> a) -> Event a -> Event a -> Event a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(mapMerge)(ident, ident, resolve, e1, e2)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeBy)  #156 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #167 (line in Coconut source)
    _coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #167 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #167 (line in Coconut source)
    def mapMerge(left: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_C_0], right: _coconut.typing.Callable[[_coconut_typevar_B_12], _coconut_typevar_C_0], both: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_B_12], _coconut_typevar_C_0], e1: MaybeEvent[_coconut_typevar_A_10], e2: MaybeEvent[_coconut_typevar_B_12]) -> MaybeEvent[_coconut_typevar_C_0]:  #167 (line in Coconut source)
        """
    mapMerge :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- a function for each way that they can happen
    """  #167 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #167 (line in Coconut source)
            if _coconut.isinstance(e1, Event):  #167 (line in Coconut source)
                if _coconut.isinstance(e2, Event) or _coconut.isinstance(e2, NoEvent):  #167 (line in Coconut source)
                    pass  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut.match_must_be_total(e2)  #167 (line in Coconut source)
            elif _coconut.isinstance(e1, NoEvent):  #167 (line in Coconut source)
                _coconut.match_unhandled(e1)  #167 (line in Coconut source)
                if _coconut.isinstance(e2, Event) or _coconut.isinstance(e2, NoEvent):  #167 (line in Coconut source)
                    pass  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut.match_must_be_total(e2)  #167 (line in Coconut source)
            else:  #167 (line in Coconut source)
                _coconut.match_must_be_total(e1)  #167 (line in Coconut source)
        if _coconut.isinstance(e1, Event) and _coconut.isinstance(e2, Event):  #179 (line in Coconut source)
            _coconut_case_x_0 = e1.x  #179 (line in Coconut source)
            _coconut_case_y_0 = e2.x  #179 (line in Coconut source)
            return Event(both(_coconut_case_x_0, _coconut_case_y_0))  #179 (line in Coconut source)
        if _coconut.isinstance(e1, Event) and _coconut.isinstance(e2, NoEvent):  #180 (line in Coconut source)
            _coconut_case_x_1 = e1.x  #180 (line in Coconut source)
            return Event(left(_coconut_case_x_1))  #180 (line in Coconut source)
        if _coconut.isinstance(e1, NoEvent) and _coconut.isinstance(e2, Event):  #181 (line in Coconut source)
            _coconut_case_y_1 = e2.x  #181 (line in Coconut source)
            return Event(right(_coconut_case_y_1))  #181 (line in Coconut source)
        if _coconut.isinstance(e1, NoEvent) and _coconut.isinstance(e2, NoEvent):  #182 (line in Coconut source)
            return noEvent  #182 (line in Coconut source)


        raise _coconut.NotImplementedError  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_match_params('5 left, right, both, e1, e2')  #167 (line in Coconut source)
    def mapMerge(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    mapMerge :: (a -> c) -> (b -> c) -> (a -> b -> c) -> Event a -> Event b -> Event c
    -- a function for each way that they can happen
    """  #167 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_6:  #179 (line in Coconut source)
            if not TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[3], Event)) if _coconut_match_args_len == 5 else False  #179 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #179 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("both" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_set_name_both = _coconut_match_args[2]  #179 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3]  #179 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[4]  #179 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, Event))) and (_coconut.isinstance(_coconut_match_temp_21, Event)):  #179 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Event, 'Event', 1)  #179 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Event, 'Event', 1)  #179 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_23 is not None):  #179 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #179 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[0]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_6 = True  #179 (line in Coconut source)
                if _coconut_match_check_6:  #179 (line in Coconut source)
                    both = _coconut_match_set_name_both  #179 (line in Coconut source)
                    x = _coconut_match_set_name_x  #179 (line in Coconut source)
                    y = _coconut_match_set_name_y  #179 (line in Coconut source)

                    return Event(both(x, y))  #179 (line in Coconut source)

        if not _coconut_match_check_6:  #180 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #180 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("left" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_args[0]  #180 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3]  #180 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[4]  #180 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Event))) and (_coconut.isinstance(_coconut_match_temp_25, NoEvent)):  #180 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Event, 'Event', 1)  #180 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_25, NoEvent, 'NoEvent', 0)  #180 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #180 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #180 (line in Coconut source)
                            if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                _coconut_match_check_6 = True  #180 (line in Coconut source)
                if _coconut_match_check_6:  #180 (line in Coconut source)
                    left = _coconut_match_set_name_left  #180 (line in Coconut source)
                    x = _coconut_match_set_name_x  #180 (line in Coconut source)

                    return Event(left(x))  #180 (line in Coconut source)

        if not _coconut_match_check_6:  #181 (line in Coconut source)
            if not TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[3], NoEvent)) if _coconut_match_args_len == 5 else False  #181 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #181 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("right" not in _coconut_match_kwargs):  #181 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_args[1]  #181 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[3]  #181 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[4]  #181 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, NoEvent))) and (_coconut.isinstance(_coconut_match_temp_29, Event)):  #181 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, NoEvent, 'NoEvent', 0)  #181 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_29, Event, 'Event', 1)  #181 (line in Coconut source)
                        if (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #181 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_31[0]  #181 (line in Coconut source)
                            if not _coconut_match_kwargs:  #181 (line in Coconut source)
                                _coconut_match_check_6 = True  #181 (line in Coconut source)
                if _coconut_match_check_6:  #181 (line in Coconut source)
                    right = _coconut_match_set_name_right  #181 (line in Coconut source)
                    y = _coconut_match_set_name_y  #181 (line in Coconut source)

                    return Event(right(y))  #181 (line in Coconut source)

        if not _coconut_match_check_6:  #182 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #182 (line in Coconut source)
                if _coconut_match_args_len == 5:  #182 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3]  #182 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[4]  #182 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, NoEvent))) and (_coconut.isinstance(_coconut_match_temp_33, NoEvent)):  #182 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, NoEvent, 'NoEvent', 0)  #182 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_match_temp_33, NoEvent, 'NoEvent', 0)  #182 (line in Coconut source)
                        if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #182 (line in Coconut source)
                            if not _coconut_match_kwargs:  #182 (line in Coconut source)
                                _coconut_match_check_6 = True  #182 (line in Coconut source)
                if _coconut_match_check_6:  #182 (line in Coconut source)

                    return noEvent  #182 (line in Coconut source)



        if _coconut_match_check_6 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapMerge[A, B, C]', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #185 (line in Coconut source)

def mergeEvents(es: _coconut.typing.Iterable[MaybeEvent[_coconut_typevar_A_11]]) -> MaybeEvent[_coconut_typevar_A_11]:  #185 (line in Coconut source)
    """
    mergeEvents :: [Event a] -> Event a
    -- the first one that happens
    """  #189 (line in Coconut source)
    return next(filter(isEvent, es), noEvent)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeEvents)  #185 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #193 (line in Coconut source)

def catEvents(es: _coconut.typing.Iterable[MaybeEvent[_coconut_typevar_A_12]]) -> MaybeEvent[T.List[_coconut_typevar_A_12]]:  #193 (line in Coconut source)
    """
    catEvents :: [Event a] -> Event [a]
    """  #196 (line in Coconut source)
    _coconut_where_happening_0 = [fromEvent(e) for e in es if isEvent(e)]  #198 (line in Coconut source)


    return Event(_coconut_where_happening_0) if _coconut_where_happening_0 else noEvent  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(catEvents)  #193 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def joinE(e1: MaybeEvent[_coconut_typevar_A_13], e2: MaybeEvent[_coconut_typevar_B_13]) -> MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_13, _coconut_typevar_B_13])]:  #201 (line in Coconut source)
    """
    joinE :: Event a -> Event b -> Event (a, b)
    -- when both happen
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(e1.__bind__)(lambda x: e2.__fmap__(lambda y: (x, y)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinE)  #201 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #209 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #209 (line in Coconut source)

def splitE(e: MaybeEvent[(_coconut.typing.Tuple[_coconut_typevar_A_14, _coconut_typevar_B_14])]) -> (_coconut.typing.Tuple[MaybeEvent[_coconut_typevar_A_14], MaybeEvent[_coconut_typevar_B_14]]):  #209 (line in Coconut source)
    """
    splitE :: Event (a, b) -> (Event a, Event b)
    """  #212 (line in Coconut source)
    return (e.__fmap__(fst), e.__fmap__(snd))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitE)  #209 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #219 (line in Coconut source)
def filterE(pred: _coconut.typing.Callable[[_coconut_typevar_A_15], bool], e: MaybeEvent[_coconut_typevar_A_15]) -> MaybeEvent[_coconut_typevar_A_15]:  #216 (line in Coconut source)
    """
    filterE :: (a -> Bool) -> Event a -> Event a
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(e.__bind__)(lambda x: e if pred(x) else noEvent)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterE)  #216 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def mapFilterE(func: _coconut.typing.Callable[[_coconut_typevar_A_16], Maybe[_coconut_typevar_B_15]], e: MaybeEvent[_coconut_typevar_A_16]) -> MaybeEvent[_coconut_typevar_B_15]:  #223 (line in Coconut source)
    """
    mapFilterE :: (a -> Maybe b) -> Event a -> Event b
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(e.__bind__)(lambda x: maybeToEvent(func(x)))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapFilterE)  #223 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #230 (line in Coconut source)

def gate(e: MaybeEvent[_coconut_typevar_A_17], open_: bool) -> MaybeEvent[_coconut_typevar_A_17]:  #230 (line in Coconut source)
    """
    gate :: Event a -> Bool -> Event a
    -- only while the gate is open
    """  #234 (line in Coconut source)
    return e if open_ else noEvent  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gate)  #230 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def maybeToEvent(m: Maybe[_coconut_typevar_A_18]) -> MaybeEvent[_coconut_typevar_A_18]:  #238 (line in Coconut source)
    """
    maybeToEvent :: Maybe a -> Event a
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(noEvent, lambda x: Event(x), m)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToEvent)  #238 (line in Coconut source)


__all__ = [  #245 (line in Coconut source)
    "MaybeEvent",  #246 (line in Coconut source)
    "NoEvent",  #247 (line in Coconut source)
    "Event",  #248 (line in Coconut source)
    "noEvent",  #249 (line in Coconut source)
    "noEventFst",  #250 (line in Coconut source)
    "noEventSnd",  #251 (line in Coconut source)
    "event",  #252 (line in Coconut source)
    "fromEvent",  #253 (line in Coconut source)
    "isEvent",  #254 (line in Coconut source)
    "isNoEvent",  #255 (line in Coconut source)
    "tag",  #256 (line in Coconut source)
    "tagWith",  #257 (line in Coconut source)
    "attach",  #258 (line in Coconut source)
    "lMerge",  #259 (line in Coconut source)
    "rMerge",  #260 (line in Coconut source)
    "merge",  #261 (line in Coconut source)
    "mergeBy",  #262 (line in Coconut source)
    "mapMerge",  #263 (line in Coconut source)
    "mergeEvents",  #264 (line in Coconut source)
    "catEvents",  #265 (line in Coconut source)
    "joinE",  #266 (line in Coconut source)
    "splitE",  #267 (line in Coconut source)
    "filterE",  #268 (line in Coconut source)
    "mapFilterE",  #269 (line in Coconut source)
    "gate",  #270 (line in Coconut source)
    "maybeToEvent"]  #271 (line in Coconut source)
