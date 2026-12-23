#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ae58d98

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Control/Monad/Reader/Class.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Reader.Class: the MonadReader class (as in Haskell's mtl),
whose ask, asks, reader, and local work in any monad with an environment:
Reader, ReaderT, RWST, plain functions, and any other monad transformer
over one of those (ask is lifted into it automatically, and local runs
the inner computation in the modified environment).

Instances: a static __reader__(func) method, where func maps the
environment to a result, and a __local__(self, func) method. The ones that
a transformer doesn't have are lifted to its inner monad (see
Control.Monad.Trans.Control).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.classes import Generalizable  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.classes import Pure  #17 (line in Coconut source)
from prelude.base.classes import Deferred  #17 (line in Coconut source)
from prelude.base.classes import DeferredBind  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_op  #18 (line in Coconut source)


def _is_function(x: T.Any) -> bool:  #21 (line in Coconut source)
    return callable(x) and not (isinstance)(x, Polymorphic) and not (defines)(x, "__fmap__")  #22 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_function)  #21 (line in Coconut source)


class MonadReader(T.Protocol):  #25 (line in Coconut source)
    """
    class Monad m => MonadReader r m | m -> r where
        reader :: (r -> a) -> m a
        local :: (r -> r) -> m a -> m a
    """  #30 (line in Coconut source)
    @staticmethod  #31 (line in Coconut source)
    def __reader__(func: T.Any, /) -> T.Any:  #32 (line in Coconut source)
        ...  #32 (line in Coconut source)


    def __local__(self, func: T.Any, /) -> T.Any:  #34 (line in Coconut source)
        ...  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

class ReaderOp(_coconut.collections.namedtuple("ReaderOp", ('func',)), Polymorphic):  #37 (line in Coconut source)
    """
    reader(func) before it knows what MonadReader it's in; resolved using
    the __reader__ method, or lifted with __lift__ (see asTypeOf)
    """  #41 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('func',)  #37 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    if TYPE_CHECKING:  #43 (line in Coconut source)
        @_coconut_tco  #43 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #43 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_tco  #43 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #44 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #45 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_sentinel  #45 (line in Coconut source)
                    self = _coconut_sentinel  #45 (line in Coconut source)
                    example = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #45 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #45 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #45 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    self = _coconut_match_set_name_self  #45 (line in Coconut source)
                    example = _coconut_match_set_name_example  #45 (line in Coconut source)
                    if (defines)(example, "__reader__"):  #45 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__reader__"))(self.func)  #45 (line in Coconut source)
                    else:  #45 (line in Coconut source)
                        _coconut_match_check_0 = False  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_sentinel  #46 (line in Coconut source)
                    self = _coconut_sentinel  #46 (line in Coconut source)
                    example = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #46 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #46 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #46 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    self = _coconut_match_set_name_self  #46 (line in Coconut source)
                    example = _coconut_match_set_name_example  #46 (line in Coconut source)
                    if (defines)(example, "__lift__"):  #46 (line in Coconut source)

                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #46 (line in Coconut source)
                    else:  #46 (line in Coconut source)
                        _coconut_match_check_0 = False  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_sentinel  #47 (line in Coconut source)
                    self = _coconut_sentinel  #47 (line in Coconut source)
                    example = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #47 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #47 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_4  #47 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_5):  #47 (line in Coconut source)
                        _coconut_match_set_name_example = _coconut_match_temp_5  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    self = _coconut_match_set_name_self  #47 (line in Coconut source)
                    example = _coconut_match_set_name_example  #47 (line in Coconut source)

                    return self.func  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_sentinel  #48 (line in Coconut source)
                    example = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #48 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_6  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    example = _coconut_match_set_name_example  #48 (line in Coconut source)

                    raise TypeError(f"no MonadReader instance for {type(example).__name__}")  #49 (line in Coconut source)


            if _coconut_match_check_0 is False:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




    @_coconut_tco  #51 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #51 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(DeferredBind)(self, func)  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "<reader>"  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #55 (line in Coconut source)

def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderOp:  #58 (line in Coconut source)
    """
    reader :: MonadReader r m => (r -> a) -> m a
    """  #61 (line in Coconut source)
    return ReaderOp(func)  #62 (line in Coconut source)


# ask :: MonadReader r m => m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #58 (line in Coconut source)


ask: ReaderOp = reader(ident)  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

asks = reader  #68 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #71 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 func, m', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "m": 'T.Any', "return": 'T.Any'})  #76 (line in Coconut source)
    def local(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func (local is overridden by
    --  the __local__ method)
    """  #71 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #71 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #71 (line in Coconut source)
        while True:  #71 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
            if not _coconut_match_check_1:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
                if TYPE_CHECKING:  #78 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #78 (line in Coconut source)
                    m = _coconut_sentinel  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #78 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_7, Pure):  #78 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_7  #78 (line in Coconut source)
                        if not _coconut_match_kwargs:  #78 (line in Coconut source)
                            _coconut_match_check_1 = True  #78 (line in Coconut source)
                if _coconut_match_check_1:  #78 (line in Coconut source)
                    m = _coconut_match_set_name_m  #78 (line in Coconut source)

                    return m  #78 (line in Coconut source)

            if not _coconut_match_check_1:  #79 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #79 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #79 (line in Coconut source)
                    func = _coconut_sentinel  #79 (line in Coconut source)
                    m = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #79 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #79 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_8  #79 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, Polymorphic):  #79 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_9  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    func = _coconut_match_set_name_func  #79 (line in Coconut source)
                    m = _coconut_match_set_name_m  #79 (line in Coconut source)

                    return _coconut_tail_call_of(Deferred)(m, _coconut_partial(local, func))  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #80 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
                if TYPE_CHECKING:  #80 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #80 (line in Coconut source)
                    func = _coconut_sentinel  #80 (line in Coconut source)
                    m = _coconut_sentinel  #80 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #80 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #80 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_10  #80 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)
                    func = _coconut_match_set_name_func  #80 (line in Coconut source)
                    m = _coconut_match_set_name_m  #80 (line in Coconut source)
                    if (defines)(m, "__local__"):  #80 (line in Coconut source)

                        return _coconut_tail_call_of(method(m, "__local__"))(func)  #80 (line in Coconut source)
                    else:  #80 (line in Coconut source)
                        _coconut_match_check_1 = False  #80 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
                if TYPE_CHECKING:  #81 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #81 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #81 (line in Coconut source)
                    func = _coconut_sentinel  #81 (line in Coconut source)
                    m = _coconut_sentinel  #81 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #81 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #81 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_12  #81 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_13  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    func = _coconut_match_set_name_func  #81 (line in Coconut source)
                    m = _coconut_match_set_name_m  #81 (line in Coconut source)
                    if (defines)(m, "__controlT__"):  #81 (line in Coconut source)

                        return _coconut_tail_call_of(_lift_op)(m, _coconut_partial(local, func), m)  #81 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        _coconut_match_check_1 = False  #81 (line in Coconut source)

            if not _coconut_match_check_1:  #82 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
                if TYPE_CHECKING:  #82 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #82 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #82 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #82 (line in Coconut source)
                    func = _coconut_sentinel  #82 (line in Coconut source)
                    m = _coconut_sentinel  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #82 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #82 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_14  #82 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, Generalizable):  #82 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_15  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    func = _coconut_match_set_name_func  #82 (line in Coconut source)
                    m = _coconut_match_set_name_m  #82 (line in Coconut source)

                    try:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = local is _coconut_recursive_func_0  #82 (line in Coconut source)
                    except _coconut.NameError:  #82 (line in Coconut source)
                        _coconut_tre_check_0 = False  #82 (line in Coconut source)
                    if _coconut_tre_check_0:  #82 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func, m.generalize())  #82 (line in Coconut source)
                        continue  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        return _coconut_tail_call_of(local)(func, m.generalize())  #82 (line in Coconut source)


            if not _coconut_match_check_1:  #83 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
                if TYPE_CHECKING:  #83 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #83 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #83 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #83 (line in Coconut source)
                    func = _coconut_sentinel  #83 (line in Coconut source)
                    m = _coconut_sentinel  #83 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #83 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #83 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_16  #83 (line in Coconut source)
                    if (_is_function)(_coconut_match_temp_17):  #83 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_17  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    func = _coconut_match_set_name_func  #83 (line in Coconut source)
                    m = _coconut_match_set_name_m  #83 (line in Coconut source)

                    return _coconut_base_compose(func, (m, 0, False))  #83 (line in Coconut source)

            if not _coconut_match_check_1:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #84 (line in Coconut source)
                    m = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #84 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_18  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
                if _coconut_match_check_1:  #84 (line in Coconut source)
                    m = _coconut_match_set_name_m  #84 (line in Coconut source)

                    raise TypeError(f"no MonadReader instance for {type(m).__name__}")  #85 (line in Coconut source)



            if _coconut_match_check_1 is False:  #71 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def local:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)
            return None  #71 (line in Coconut source)

    _coconut_recursive_func_0 = local  #71 (line in Coconut source)



__all__ = [  #88 (line in Coconut source)
    "ReaderOp",  #89 (line in Coconut source)
    "reader",  #90 (line in Coconut source)
    "ask",  #91 (line in Coconut source)
    "asks",  #92 (line in Coconut source)
    "local",  #93 (line in Coconut source)
    "MonadReader"]  #94 (line in Coconut source)
