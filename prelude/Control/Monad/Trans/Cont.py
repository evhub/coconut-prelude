#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf7587d3e

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Cont.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Cont: the continuation monad transformer ContT, with
callCC and delimited continuations (reset/shift).

Cont r a is ContT over the identity monad: its continuations return plain
values, so Cont and ContT share one implementation here.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import Pure  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #13 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #13 (line in Coconut source)


class ContT(_coconut.collections.namedtuple("ContT", ('action',)), Monadic[T.Any]):  #16 (line in Coconut source)
    """
    newtype ContT r m a = ContT {runContT :: (a -> m r) -> m r}
    -- ContT(func) wraps a function that takes the rest of the computation
    --  (the continuation) and produces the final result; binds are run by
    --  a loop, so long chains run in constant stack space
    """  #22 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('action',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> ContT:  #24 (line in Coconut source)
        return ContT(Pure(x))  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ContT:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ContT(Pure(func(a))))  #26 (line in Coconut source)


    def __bind__(self, func: T.Any) -> ContT:  #28 (line in Coconut source)
        return ContT(Bind(self, func))  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    def __lift__(m: T.Any) -> ContT:  #31 (line in Coconut source)
        return ContT(_Lifted(m))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    @_coconut_tco  #34 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ContT:  #34 (line in Coconut source)
        return _coconut_tail_call_of(ContT.__lift__)(liftIO(io))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __callCC__(func: T.Any) -> ContT:  #37 (line in Coconut source)
        return _coconut_tail_call_of(callCC)(func)  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __local__(self, func: T.Any) -> ContT:  #39 (line in Coconut source)
        return _coconut_tail_call_of(liftLocal)(ask, local, func, self)  #39 (line in Coconut source)


    def __repr__(self) -> str:  #41 (line in Coconut source)
        return "<ContT>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

Cont = ContT  #44 (line in Coconut source)

_nullContT: ContT = ContT(Pure(None))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def asContT(m: T.Any) -> ContT:  #49 (line in Coconut source)
    """
    asContT :: ContT r m a -> ContT r m a
    -- resolves placeholders like pure(x) and lift(m) to ContT
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullContT)  #54 (line in Coconut source)


# Continuations are objects whose apply method makes a tail call, which
#  Coconut's tail call optimization follows (it doesn't follow partials or
#  closures), so running a chain of binds doesn't grow the stack.


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asContT)  #49 (line in Coconut source)


class _Then(_coconut.collections.namedtuple("_Then", ('func', 'k'))):  #62 (line in Coconut source)
    """The continuation a => runContT(func(a), k)."""  #63 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('func', 'k')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, k,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asContT(self.func(a)), self.k)  #65 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self.apply)(a)  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #67 (line in Coconut source)

class _Final(_coconut.collections.namedtuple("_Final", ('func',))):  #70 (line in Coconut source)
    """The continuation a user passed to runContT."""  #71 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('func',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    @_coconut_tco  #73 (line in Coconut source)
    def apply(self, a: T.Any) -> T.Any:  #73 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __call__(self, a: T.Any) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(self.func)(a)  #75 (line in Coconut source)


# What a ContT can hold instead of a function, for _run to interpret (since
#  what a function calls can't be a tail call of _run's):



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

class _Lifted(_coconut.collections.namedtuple("_Lifted", ('m',))):  #82 (line in Coconut source)
    """An action in the inner monad."""  #83 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('m',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class _CallCC(_coconut.collections.namedtuple("_CallCC", ('func',))):  #86 (line in Coconut source)
    """callCC(func)."""  #87 (line in Coconut source)


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('func',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class _Escape(_coconut.collections.namedtuple("_Escape", ('cont', 'a'))):  #90 (line in Coconut source)
    """Runs the rest of the computation from a callCC, ignoring what comes next."""  #91 (line in Coconut source)


    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('cont', 'a')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cont, a,) = _coconut.data_field_getters(2)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def _run(m: ContT, k: T.Any) -> T.Any:  #94 (line in Coconut source)
    while True:  #94 (line in Coconut source)
        _coconut_case_match_to_0 = m.action  #95 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #96 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #96 (line in Coconut source)
        if TYPE_CHECKING:  #96 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #96 (line in Coconut source)
            inner = _coconut_sentinel  #96 (line in Coconut source)
            func = _coconut_sentinel  #96 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind):  #96 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  #96 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #96 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #96 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0[1]  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
        if _coconut_case_match_check_0:  #96 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #96 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #96 (line in Coconut source)
            if _coconut_match_set_name_func is not _coconut_sentinel:  #96 (line in Coconut source)
                func = _coconut_match_set_name_func  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            try:  #97 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #97 (line in Coconut source)
            except _coconut.NameError:  #97 (line in Coconut source)
                _coconut_tre_check_0 = False  #97 (line in Coconut source)
            if _coconut_tre_check_0:  #97 (line in Coconut source)
                (m, k,) = (asContT(inner), _Then(func, k),)  #97 (line in Coconut source)
                continue  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asContT(inner), _Then(func, k))  #97 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #98 (line in Coconut source)
                a = _coconut_sentinel  #98 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Pure):  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Pure, 'Pure', 1)  #98 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #98 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #98 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_case_match_check_0:  #98 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #98 (line in Coconut source)
                    a = _coconut_match_set_name_a  #98 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
                return _coconut_tail_call_of(k.apply)(a)  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
                b = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lifted):  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lifted, '_Lifted', 1)  #100 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #100 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Pure):  #100 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Pure, 'Pure', 1)  #100 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #100 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #100 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_case_match_check_0:  #100 (line in Coconut source)
                if _coconut_match_set_name_b is not _coconut_sentinel:  #100 (line in Coconut source)
                    b = _coconut_match_set_name_b  #100 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
                return _coconut_tail_call_of(k.apply)(b)  #101 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
            _coconut_match_set_name_action = _coconut_sentinel  #102 (line in Coconut source)
            if TYPE_CHECKING:  #102 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #102 (line in Coconut source)
                action = _coconut_sentinel  #102 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Lifted):  #102 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, _Lifted, '_Lifted', 1)  #102 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #102 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_5[0]  #102 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_case_match_check_0:  #102 (line in Coconut source)
                if _coconut_match_set_name_action is not _coconut_sentinel:  #102 (line in Coconut source)
                    action = _coconut_match_set_name_action  #102 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #102 (line in Coconut source)
                return _coconut_tail_call_of((bind))(action, k)  #103 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
                body = _coconut_sentinel  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _CallCC):  #104 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _CallCC, '_CallCC', 1)  #104 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #104 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_6[0]  #104 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_0:  #104 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #104 (line in Coconut source)
                    body = _coconut_match_set_name_body  #104 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #104 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asContT(body(lambda x: ContT(_Escape(k, x)))), k)  #105 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #106 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
                cont = _coconut_sentinel  #106 (line in Coconut source)
                c = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Escape):  #106 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Escape, '_Escape', 2)  #106 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #106 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_match_temp_7[0]  #106 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_7[1]  #106 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_case_match_check_0:  #106 (line in Coconut source)
                if _coconut_match_set_name_cont is not _coconut_sentinel:  #106 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #106 (line in Coconut source)
                if _coconut_match_set_name_c is not _coconut_sentinel:  #106 (line in Coconut source)
                    c = _coconut_match_set_name_c  #106 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
                return _coconut_tail_call_of(cont.apply)(c)  #107 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
            run = _coconut_case_match_to_0  #108 (line in Coconut source)
            return _coconut_tail_call_of(run)(k)  #109 (line in Coconut source)
        return None  #94 (line in Coconut source)

_coconut_recursive_func_0 = _run  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #94 (line in Coconut source)


def _as_cont(k: T.Any) -> T.Any:  #112 (line in Coconut source)
    return k if (isinstance)(k, (_Then, _Final)) else _Final(k)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_cont)  #112 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def runContT(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #116 (line in Coconut source)
    """
    runContT :: ContT r m a -> (a -> m r) -> m r
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asContT(m), _as_cont(k))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runContT)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def evalContT(m: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    evalContT :: Monad m => ContT r m r -> m r
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, pure)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalContT)  #123 (line in Coconut source)


def cont(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #130 (line in Coconut source)
    """
    cont :: ((a -> r) -> r) -> Cont r a
    """  #133 (line in Coconut source)
    return ContT(func)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cont)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def runCont(m: T.Any, k: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #137 (line in Coconut source)
    """
    runCont :: Cont r a -> (a -> r) -> r
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, k)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCont)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def evalCont(m: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    evalCont :: Cont r r -> r
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(runContT)(m, ident)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalCont)  #144 (line in Coconut source)


def mapContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #151 (line in Coconut source)
    """
    mapContT :: (m r -> m r) -> ContT r m a -> ContT r m a
    -- applies func to the final result
    """  #155 (line in Coconut source)
    return ContT(lambda k: func(runContT(m, k)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapContT)  #151 (line in Coconut source)


def withContT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #159 (line in Coconut source)
    """
    withContT :: ((b -> m r) -> (a -> m r)) -> ContT r m a -> ContT r m b
    -- transforms the continuation passed to m
    """  #163 (line in Coconut source)
    return ContT(lambda k: runContT(m, func(k)))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withContT)  #159 (line in Coconut source)


mapCont = mapContT  #167 (line in Coconut source)
withCont = withContT  #168 (line in Coconut source)


def callCC(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], ContT]], T.Any]) -> ContT:  #171 (line in Coconut source)
    """
    callCC :: ((a -> ContT r m b) -> ContT r m a) -> ContT r m a
    -- call with current continuation: func gets an escape function, and
    --  calling escape(x) makes the whole callCC(...) return x at once
    """  #176 (line in Coconut source)
    return ContT(_CallCC(func))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(callCC)  #171 (line in Coconut source)


def resetT(m: T.Any) -> ContT:  #180 (line in Coconut source)
    """
    resetT :: Monad m => ContT r m r -> ContT r' m r
    -- delimits the continuations captured by shiftT inside m
    """  #184 (line in Coconut source)
    return ContT(lambda k: (bind)(evalContT(m), k))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resetT)  #180 (line in Coconut source)


def shiftT(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #188 (line in Coconut source)
    """
    shiftT :: Monad m => ((a -> m r) -> ContT r m r) -> ContT r m a
    -- captures the continuation up to the nearest resetT as a function
    """  #192 (line in Coconut source)
    return ContT(lambda k: evalContT(func(k)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shiftT)  #188 (line in Coconut source)


def reset(m: T.Any) -> ContT:  #196 (line in Coconut source)
    """
    reset :: Cont r r -> Cont r' r
    -- delimits the continuations captured by shift inside m
    """  #200 (line in Coconut source)
    return ContT(lambda k: k(evalCont(m)))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reset)  #196 (line in Coconut source)


def shift(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> ContT:  #204 (line in Coconut source)
    """
    shift :: ((a -> r) -> Cont r r) -> Cont r a
    -- captures the continuation up to the nearest reset as a function
    """  #208 (line in Coconut source)
    return ContT(lambda k: evalCont(func(k)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shift)  #204 (line in Coconut source)


def liftLocal(asking: T.Any, locally: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ContT:  #212 (line in Coconut source)
    """
    liftLocal :: Monad m => m r' -> ((r' -> r') -> m r -> m r) -> (r' -> r') -> ContT r m a -> ContT r m a
    -- runs m in the changed environment, but its continuation in the
    --  original one
    """  #219 (line in Coconut source)
    return ContT(lambda k: (bind)(asking, (lambda r: locally(func, runContT(m, lambda a: locally(const(r), k(a)))))))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftLocal)  #212 (line in Coconut source)


__all__ = ["ContT", "Cont", "asContT", "runContT", "evalContT", "cont", "runCont", "evalCont", "mapContT", "withContT", "mapCont", "withCont", "callCC", "resetT", "shiftT", "reset", "shift", "liftLocal"]  #223 (line in Coconut source)
