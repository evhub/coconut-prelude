#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1450e8b8

# Compiled with Coconut version 3.3.1-post_dev20
# This file was compiled from ../../../../prelude-source/Control/Monad/Reader/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Reader.Class: the MonadReader class (as in Haskell's mtl),
whose ask, asks, reader, and local work in any monad with an environment:
Reader, ReaderT, RWST, plain functions, and any other monad transformer
over one of those (ask is lifted into it automatically, and local runs
the inner computation in the modified environment).

Instances: a static __reader__(func) method, where func maps the
environment to a result, and a __local__(self, func) method.
Transformers without __reader__ lift it with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev20', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import bind  #15 (line in Coconut source)
from prelude.base.classes import Polymorphic  #15 (line in Coconut source)
from prelude.base.classes import Pure  #15 (line in Coconut source)
from prelude.base.classes import Deferred  #15 (line in Coconut source)


def _is_function(x: T.Any) -> bool:  #18 (line in Coconut source)
    return callable(x) and not (isinstance)(x, Polymorphic) and not (hasattr)(x, "__fmap__")  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #18 (line in Coconut source)


class ReaderOp(_coconut.collections.namedtuple("ReaderOp", ('func',)), Polymorphic):  #22 (line in Coconut source)
    """
    reader(func) before it knows what MonadReader it's in; resolved using
    the __reader__ method, or lifted with __lift__ (see asTypeOf)
    """  #26 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('func',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    if TYPE_CHECKING:  #28 (line in Coconut source)
        @_coconut_tco  #28 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #28 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        @_coconut_tco  #28 (line in Coconut source)
        @_coconut_mark_as_match  #29 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #28 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #28 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #28 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #28 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #28 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #28 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #28 (line in Coconut source)
            if not _coconut_match_check_0:  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #30 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #30 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #30 (line in Coconut source)
                if TYPE_CHECKING:  #30 (line in Coconut source)
                    self = _coconut_sentinel  #30 (line in Coconut source)
                    example = _coconut_sentinel  #30 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #30 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #30 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #30 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #30 (line in Coconut source)
                        self = _coconut_match_set_name_self  #30 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #30 (line in Coconut source)
                        example = _coconut_match_set_name_example  #30 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(example, "__reader__")):  #30 (line in Coconut source)
                    _coconut_match_check_0 = False  #30 (line in Coconut source)

                if _coconut_match_check_0:  #30 (line in Coconut source)

                        if TYPE_CHECKING:  #30 (line in Coconut source)
                            assert (hasattr)(example, "__reader__")  #30 (line in Coconut source)
                        return _coconut_tail_call_of(example.__reader__)(self.func)  #30 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #31 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                    self = _coconut_sentinel  #31 (line in Coconut source)
                    example = _coconut_sentinel  #31 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #31 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #31 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #31 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #31 (line in Coconut source)
                        self = _coconut_match_set_name_self  #31 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #31 (line in Coconut source)
                        example = _coconut_match_set_name_example  #31 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(example, "__lift__")):  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

                if _coconut_match_check_0:  #31 (line in Coconut source)

                        if TYPE_CHECKING:  #31 (line in Coconut source)
                            assert (hasattr)(example, "__lift__")  #31 (line in Coconut source)
                        return _coconut_tail_call_of(example.__lift__)(self)  #31 (line in Coconut source)

            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #32 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #32 (line in Coconut source)
                if TYPE_CHECKING:  #32 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                    self = _coconut_sentinel  #32 (line in Coconut source)
                    example = _coconut_sentinel  #32 (line in Coconut source)
                if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #32 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #32 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_5):  #32 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_4  #32 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_5  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #32 (line in Coconut source)
                        self = _coconut_match_set_name_self  #32 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #32 (line in Coconut source)
                        example = _coconut_match_set_name_example  #32 (line in Coconut source)

                if _coconut_match_check_0:  #32 (line in Coconut source)

                        return self.func  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
                    example = _coconut_sentinel  #33 (line in Coconut source)
                if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #33 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_6  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #33 (line in Coconut source)
                        example = _coconut_match_set_name_example  #33 (line in Coconut source)

                if _coconut_match_check_0:  #33 (line in Coconut source)

                        raise TypeError("no MonadReader instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #34 (line in Coconut source)


            if _coconut_match_check_0 is False:  #28 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #28 (line in Coconut source)




    @_coconut_tco  #36 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #36 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #36 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #38 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #38 (line in Coconut source)


    def __repr__(self) -> str:  #40 (line in Coconut source)
        return "<reader>"  #40 (line in Coconut source)



@_coconut_tco  #43 (line in Coconut source)
def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderOp:  #43 (line in Coconut source)
    """
    reader :: MonadReader r m => (r -> a) -> m a
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(ReaderOp)(func)  #47 (line in Coconut source)


# ask :: MonadReader r m => m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #43 (line in Coconut source)


ask: ReaderOp = reader(ident)  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)

asks = reader  #53 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #56 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_mark_as_match  #61 (line in Coconut source)
    def local(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #56 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #56 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #56 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #56 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #63 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                m = _coconut_sentinel  #63 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #63 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Pure):  #63 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_7  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #63 (line in Coconut source)
                    m = _coconut_match_set_name_m  #63 (line in Coconut source)

            if _coconut_match_check_1:  #63 (line in Coconut source)

                    return m  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #64 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #64 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
                func = _coconut_sentinel  #64 (line in Coconut source)
                m = _coconut_sentinel  #64 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #64 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #64 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Polymorphic):  #64 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #64 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #64 (line in Coconut source)
                    func = _coconut_match_set_name_func  #64 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #64 (line in Coconut source)
                    m = _coconut_match_set_name_m  #64 (line in Coconut source)

            if _coconut_match_check_1:  #64 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_partial(local, func))  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #65 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                func = _coconut_sentinel  #65 (line in Coconut source)
                m = _coconut_sentinel  #65 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #65 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #65 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #65 (line in Coconut source)
                    m = _coconut_match_set_name_m  #65 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(m, "__local__")):  #65 (line in Coconut source)
                _coconut_match_check_1 = False  #65 (line in Coconut source)

            if _coconut_match_check_1:  #65 (line in Coconut source)

                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        assert (hasattr)(m, "__local__")  #65 (line in Coconut source)
                    return _coconut_tail_call_of(m.__local__)(func)  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #66 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #66 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                func = _coconut_sentinel  #66 (line in Coconut source)
                m = _coconut_sentinel  #66 (line in Coconut source)
            if (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #66 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_13):  #66 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_12  #66 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #66 (line in Coconut source)
                    if not _coconut_match_kwargs:  #66 (line in Coconut source)
                        _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #66 (line in Coconut source)
                    func = _coconut_match_set_name_func  #66 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #66 (line in Coconut source)
                    m = _coconut_match_set_name_m  #66 (line in Coconut source)

            if _coconut_match_check_1:  #66 (line in Coconut source)

                    return _coconut_base_compose(func, (m, 0, False))  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                m = _coconut_sentinel  #67 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #67 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #67 (line in Coconut source)
                    m = _coconut_match_set_name_m  #67 (line in Coconut source)

            if _coconut_match_check_1:  #67 (line in Coconut source)

                    raise TypeError("no MonadReader instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #68 (line in Coconut source)



        if _coconut_match_check_1 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def local:', _coconut_match_args)  #56 (line in Coconut source)




__all__ = ["ReaderOp", "reader", "ask", "asks", "local"]  #71 (line in Coconut source)
