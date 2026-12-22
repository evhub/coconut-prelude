#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb0d8237

# Compiled with Coconut version 3.4.0-post_dev11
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.instances import defines  #15 (line in Coconut source)
from prelude.base.instances import method  #15 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import Polymorphic  #16 (line in Coconut source)
from prelude.base.classes import Pure  #16 (line in Coconut source)
from prelude.base.classes import Deferred  #16 (line in Coconut source)


def _is_function(x: T.Any) -> bool:  #19 (line in Coconut source)
    return callable(x) and not (isinstance)(x, Polymorphic) and not (defines)(x, "__fmap__")  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #19 (line in Coconut source)


class ReaderOp(_coconut.collections.namedtuple("ReaderOp", ('func',)), Polymorphic):  #23 (line in Coconut source)
    """
    reader(func) before it knows what MonadReader it's in; resolved using
    the __reader__ method, or lifted with __lift__ (see asTypeOf)
    """  #27 (line in Coconut source)

    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('func',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    if TYPE_CHECKING:  #29 (line in Coconut source)
        @_coconut_tco  #29 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #29 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        @_coconut_tco  #29 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #30 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #29 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
            if TYPE_CHECKING:  #29 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #29 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #31 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    self = _coconut_sentinel  #31 (line in Coconut source)
                    example = _coconut_sentinel  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #31 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #31 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #31 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #31 (line in Coconut source)
                        self = _coconut_match_set_name_self  #31 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #31 (line in Coconut source)
                        example = _coconut_match_set_name_example  #31 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__reader__")):  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)

                if _coconut_match_check_0:  #31 (line in Coconut source)

                        if TYPE_CHECKING:  #31 (line in Coconut source)
                            assert (defines)(example, "__reader__")  #31 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__reader__"))(self.func)  #31 (line in Coconut source)

            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #32 (line in Coconut source)
                if TYPE_CHECKING:  #32 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #32 (line in Coconut source)
                    self = _coconut_sentinel  #32 (line in Coconut source)
                    example = _coconut_sentinel  #32 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #32 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #32 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #32 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #32 (line in Coconut source)
                        self = _coconut_match_set_name_self  #32 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #32 (line in Coconut source)
                        example = _coconut_match_set_name_example  #32 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #32 (line in Coconut source)
                    _coconut_match_check_0 = False  #32 (line in Coconut source)

                if _coconut_match_check_0:  #32 (line in Coconut source)

                        if TYPE_CHECKING:  #32 (line in Coconut source)
                            assert (defines)(example, "__lift__")  #32 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #33 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #33 (line in Coconut source)
                if TYPE_CHECKING:  #33 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #33 (line in Coconut source)
                    self = _coconut_sentinel  #33 (line in Coconut source)
                    example = _coconut_sentinel  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #33 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #33 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_5):  #33 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_4  #33 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_5  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #33 (line in Coconut source)
                        self = _coconut_match_set_name_self  #33 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #33 (line in Coconut source)
                        example = _coconut_match_set_name_example  #33 (line in Coconut source)

                if _coconut_match_check_0:  #33 (line in Coconut source)

                        return self.func  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #34 (line in Coconut source)
                if TYPE_CHECKING:  #34 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #34 (line in Coconut source)
                    example = _coconut_sentinel  #34 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #34 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_6  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #34 (line in Coconut source)
                        example = _coconut_match_set_name_example  #34 (line in Coconut source)

                if _coconut_match_check_0:  #34 (line in Coconut source)

                        raise TypeError("no MonadReader instance for {_coconut_format_0}".format(_coconut_format_0=(type(example).__name__)))  #35 (line in Coconut source)


            if _coconut_match_check_0 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #29 (line in Coconut source)




    @_coconut_tco  #37 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #37 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #39 (line in Coconut source)


    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<reader>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderOp:  #44 (line in Coconut source)
    """
    reader :: MonadReader r m => (r -> a) -> m a
    """  #47 (line in Coconut source)
    return ReaderOp(func)  #48 (line in Coconut source)


# ask :: MonadReader r m => m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #44 (line in Coconut source)


ask: ReaderOp = reader(ident)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

asks = reader  #54 (line in Coconut source)


if TYPE_CHECKING:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #57 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #57 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    @_coconut_tco  #57 (line in Coconut source)
    @_coconut_match_params('0 func, m', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'T.Any', "return": 'T.Any'})  #62 (line in Coconut source)
    def local(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #57 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #57 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #57 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #57 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                m = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #64 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_7, Pure):  #64 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_7  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #64 (line in Coconut source)
                    m = _coconut_match_set_name_m  #64 (line in Coconut source)

            if _coconut_match_check_1:  #64 (line in Coconut source)

                    return m  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #65 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                func = _coconut_sentinel  #65 (line in Coconut source)
                m = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #65 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #65 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_9, Polymorphic):  #65 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #65 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_9  #65 (line in Coconut source)
                    if not _coconut_match_kwargs:  #65 (line in Coconut source)
                        _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #65 (line in Coconut source)
                    func = _coconut_match_set_name_func  #65 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #65 (line in Coconut source)
                    m = _coconut_match_set_name_m  #65 (line in Coconut source)

            if _coconut_match_check_1:  #65 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_partial(local, func))  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #66 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                func = _coconut_sentinel  #66 (line in Coconut source)
                m = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #66 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #66 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #66 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_11  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #66 (line in Coconut source)
                    func = _coconut_match_set_name_func  #66 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #66 (line in Coconut source)
                    m = _coconut_match_set_name_m  #66 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(m, "__local__")):  #66 (line in Coconut source)
                _coconut_match_check_1 = False  #66 (line in Coconut source)

            if _coconut_match_check_1:  #66 (line in Coconut source)

                    if TYPE_CHECKING:  #66 (line in Coconut source)
                        assert (defines)(m, "__local__")  #66 (line in Coconut source)
                    return _coconut_tail_call_of(method(m, "__local__"))(func)  #66 (line in Coconut source)

        if not _coconut_match_check_1:  #67 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #67 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #67 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #67 (line in Coconut source)
            if TYPE_CHECKING:  #67 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #67 (line in Coconut source)
                func = _coconut_sentinel  #67 (line in Coconut source)
                m = _coconut_sentinel  #67 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #67 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #67 (line in Coconut source)
                if (_is_function)(_coconut_match_temp_13):  #67 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_12  #67 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #67 (line in Coconut source)
                    if not _coconut_match_kwargs:  #67 (line in Coconut source)
                        _coconut_match_check_1 = True  #67 (line in Coconut source)
            if _coconut_match_check_1:  #67 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #67 (line in Coconut source)
                    func = _coconut_match_set_name_func  #67 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #67 (line in Coconut source)
                    m = _coconut_match_set_name_m  #67 (line in Coconut source)

            if _coconut_match_check_1:  #67 (line in Coconut source)

                    return _coconut_base_compose(func, (m, 0, False))  #67 (line in Coconut source)

        if not _coconut_match_check_1:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #68 (line in Coconut source)
                m = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #68 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_14  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #68 (line in Coconut source)
                    m = _coconut_match_set_name_m  #68 (line in Coconut source)

            if _coconut_match_check_1:  #68 (line in Coconut source)

                    raise TypeError("no MonadReader instance for {_coconut_format_0}".format(_coconut_format_0=(type(m).__name__)))  #69 (line in Coconut source)



        if _coconut_match_check_1 is False:  #57 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def local:', _coconut_match_args)  #57 (line in Coconut source)




__all__ = ["ReaderOp", "reader", "ask", "asks", "local"]  #72 (line in Coconut source)
