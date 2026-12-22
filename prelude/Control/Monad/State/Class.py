#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b316ae0

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/State/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.State.Class: the MonadState class (as in Haskell's mtl), whose
get, put, state, modify, and gets work in any monad with a state: State,
StateT, RWST, and any other monad transformer over one of those, into which
they are lifted automatically (e.g. get in an ExceptT over a StateT).

Instances: a static __state__(func) method, where func maps a state to a
(result, new state) pair. Transformers without __state__ lift it with
__lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import Deferred  #15 (line in Coconut source)


class MonadState(T.Protocol):  #18 (line in Coconut source)
    """
    class Monad m => MonadState s m | m -> s where
        state :: (s -> (a, s)) -> m a
    -- get, put, and the rest come from state
    """  #23 (line in Coconut source)
    @staticmethod  #24 (line in Coconut source)
    def __state__(func: T.Any, /) -> T.Any:  #25 (line in Coconut source)
        ...  #25 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)

class StateOp(_coconut.collections.namedtuple("StateOp", ('func',)), Polymorphic):  #28 (line in Coconut source)
    """
    state(func) before it knows what MonadState it's in; resolved using the
    __state__ method, or lifted with __lift__ (see asTypeOf)
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('func',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #34 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #35 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #36 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    self = _coconut_sentinel  #36 (line in Coconut source)
                    example = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #36 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #36 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #36 (line in Coconut source)
                    if not _coconut_match_kwargs:  #36 (line in Coconut source)
                        _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #36 (line in Coconut source)
                        self = _coconut_match_set_name_self  #36 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #36 (line in Coconut source)
                        example = _coconut_match_set_name_example  #36 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__state__")):  #36 (line in Coconut source)
                    _coconut_match_check_0 = False  #36 (line in Coconut source)

                if _coconut_match_check_0:  #36 (line in Coconut source)

                        if TYPE_CHECKING:  #36 (line in Coconut source)
                            assert (defines)(example, "__state__")  #36 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__state__"))(self.func)  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #37 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                    self = _coconut_sentinel  #37 (line in Coconut source)
                    example = _coconut_sentinel  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #37 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #37 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #37 (line in Coconut source)
                        self = _coconut_match_set_name_self  #37 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #37 (line in Coconut source)
                        example = _coconut_match_set_name_example  #37 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #37 (line in Coconut source)
                    _coconut_match_check_0 = False  #37 (line in Coconut source)

                if _coconut_match_check_0:  #37 (line in Coconut source)

                        if TYPE_CHECKING:  #37 (line in Coconut source)
                            assert (defines)(example, "__lift__")  #37 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    example = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #38 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #38 (line in Coconut source)
                        example = _coconut_match_set_name_example  #38 (line in Coconut source)

                if _coconut_match_check_0:  #38 (line in Coconut source)

                        raise TypeError("no MonadState instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #39 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #34 (line in Coconut source)




    @_coconut_tco  #41 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #43 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #43 (line in Coconut source)


    def __repr__(self) -> str:  #45 (line in Coconut source)
        return "<state>"  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

def state(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> StateOp:  #48 (line in Coconut source)
    """
    state :: MonadState s m => (s -> (a, s)) -> m a
    """  #51 (line in Coconut source)
    return StateOp(func)  #52 (line in Coconut source)


# get :: MonadState s m => m s
if not TYPE_CHECKING: _coconut_lazy_annotate_def(state)  #48 (line in Coconut source)


get: StateOp = state(lambda s: (s, s))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def put(s: T.Any) -> StateOp:  #59 (line in Coconut source)
    """
    put :: MonadState s m => s -> m ()
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda _: ((), s))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateOp:  #66 (line in Coconut source)
    """
    modify :: MonadState s m => (s -> s) -> m ()
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda s: ((), func(s)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #66 (line in Coconut source)


modify_ = modify  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def gets(func: _coconut.typing.Callable[[T.Any], T.Any]) -> StateOp:  #76 (line in Coconut source)
    """
    gets :: MonadState s m => (s -> a) -> m a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(state)(lambda s: (func(s), s))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gets)  #76 (line in Coconut source)


__all__ = ["StateOp", "state", "get", "put", "modify", "modify_", "gets", "MonadState"]  #83 (line in Coconut source)
