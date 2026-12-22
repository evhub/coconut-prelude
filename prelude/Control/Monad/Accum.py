#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaaa9bb

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Control/Monad/Accum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Accum: the MonadAccum class (as in Haskell's mtl), whose
accum, look, looks, and add work in AccumT and in any other monad
transformer over it, into which they are lifted automatically.

Instances: a static __accum__(func) method, where func maps the history to a
(result, what to add to it) pair. Transformers without __accum__ lift it
with __lift__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.base.classes import Polymorphic  #14 (line in Coconut source)
from prelude.base.classes import Deferred  #14 (line in Coconut source)
from prelude.base.classes import noInstance  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import Accum  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccum  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import execAccum  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import evalAccum  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccum  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import AccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import execAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import evalAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import readerToAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import writerToAccumT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import accumToStateT  # NOQA (re-exported, as mtl does)  #15 (line in Coconut source)


class MonadAccum(T.Protocol):  #32 (line in Coconut source)
    """
    class (Monoid w, Monad m) => MonadAccum w m | m -> w where
        accum :: (w -> (a, w)) -> m a
    """  #36 (line in Coconut source)
    @staticmethod  #37 (line in Coconut source)
    def __accum__(func: T.Any, /) -> T.Any:  #38 (line in Coconut source)
        ...  #38 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #38 (line in Coconut source)

class AccumOp(_coconut.collections.namedtuple("AccumOp", ('func',)), Polymorphic):  #41 (line in Coconut source)
    """
    accum(func) before it knows what MonadAccum it's in; resolved using the
    __accum__ method, or lifted with __lift__ (see asTypeOf)
    """  #45 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('func',)  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    if TYPE_CHECKING:  #47 (line in Coconut source)
        @_coconut_tco  #47 (line in Coconut source)
        def resolve_as(self, example: T.Any) -> T.Any:  #47 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        @_coconut_tco  #47 (line in Coconut source)
        @_coconut_match_params('0 self, example', {"example": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #48 (line in Coconut source)
        def resolve_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #47 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #47 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #47 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #47 (line in Coconut source)
            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #49 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    self = _coconut_sentinel  #49 (line in Coconut source)
                    example = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #49 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #49 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #49 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_1  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #49 (line in Coconut source)
                        self = _coconut_match_set_name_self  #49 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #49 (line in Coconut source)
                        example = _coconut_match_set_name_example  #49 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__accum__")):  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

                if _coconut_match_check_0:  #49 (line in Coconut source)

                        if TYPE_CHECKING:  #49 (line in Coconut source)
                            assert (defines)(example, "__accum__")  #49 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__accum__"))(self.func)  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                _coconut_match_set_name_self = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #50 (line in Coconut source)
                if TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
                    self = _coconut_sentinel  #50 (line in Coconut source)
                    example = _coconut_sentinel  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #50 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_2  #50 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_3  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    if _coconut_match_set_name_self is not _coconut_sentinel:  #50 (line in Coconut source)
                        self = _coconut_match_set_name_self  #50 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #50 (line in Coconut source)
                        example = _coconut_match_set_name_example  #50 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(example, "__lift__")):  #50 (line in Coconut source)
                    _coconut_match_check_0 = False  #50 (line in Coconut source)

                if _coconut_match_check_0:  #50 (line in Coconut source)

                        if TYPE_CHECKING:  #50 (line in Coconut source)
                            assert (defines)(example, "__lift__")  #50 (line in Coconut source)
                        return _coconut_tail_call_of(method(example, "__lift__"))(self)  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_sentinel  #51 (line in Coconut source)
                if TYPE_CHECKING:  #51 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                    example = _coconut_sentinel  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #51 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_4  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    if _coconut_match_set_name_example is not _coconut_sentinel:  #51 (line in Coconut source)
                        example = _coconut_match_set_name_example  #51 (line in Coconut source)

                if _coconut_match_check_0:  #51 (line in Coconut source)

                        return _coconut_tail_call_of(noInstance)("MonadAccum", example)  #51 (line in Coconut source)


            if _coconut_match_check_0 is False:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def resolve_as:', _coconut_match_args)  #47 (line in Coconut source)




    @_coconut_tco  #53 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> T.Any:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_partial(fmap, func))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __bind__(self, func: T.Any) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Deferred)(self, _coconut_complex_partial(bind, {1: func}, 2, ()))  #55 (line in Coconut source)


    def __repr__(self) -> str:  #57 (line in Coconut source)
        return "<accum>"  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

def accum(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> AccumOp:  #60 (line in Coconut source)
    """
    accum :: MonadAccum w m => (w -> (a, w)) -> m a
    """  #63 (line in Coconut source)
    return AccumOp(func)  #64 (line in Coconut source)


# look :: MonadAccum w m => m w
if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #60 (line in Coconut source)


look: AccumOp = accum(lambda w: (w, mempty))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def looks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> AccumOp:  #71 (line in Coconut source)
    """
    looks :: MonadAccum w m => (w -> a) -> m a
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(accum)(lambda w: (func(w), mempty))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(looks)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def add(w: T.Any) -> AccumOp:  #78 (line in Coconut source)
    """
    add :: MonadAccum w m => w -> m ()
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(accum)(lambda _: ((), w))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #78 (line in Coconut source)


__all__ = ["AccumT", "runAccumT", "execAccumT", "evalAccumT", "runAccum", "execAccum", "evalAccum", "AccumOp", "accum", "look", "looks", "add", "MonadAccum", "Accum", "mapAccum", "mapAccumT", "readerToAccumT", "writerToAccumT", "accumToStateT"]  #85 (line in Coconut source)
