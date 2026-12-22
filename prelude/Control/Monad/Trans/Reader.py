#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c6b5b61

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Reader.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Reader: the ReaderT monad transformer, which adds a
read-only environment to an inner monad.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #12 (line in Coconut source)


class ReaderT(_coconut.collections.namedtuple("ReaderT", ('action',)), Monadic[T.Any]):  #15 (line in Coconut source)
    """
    newtype ReaderT r m a = ReaderT {runReaderT :: r -> m a}
    -- binds are run by a loop, so long chains of binds run in constant
    --  stack space when the inner monad is pure or stack-safe itself
    """  #20 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('action',)  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)

    @staticmethod  #21 (line in Coconut source)
    def __pure__(x: T.Any) -> ReaderT:  #22 (line in Coconut source)
        return ReaderT(lambda _: pure(x))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> ReaderT:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda a: ReaderT(lambda _: pure(func(a))))  #24 (line in Coconut source)


    def __bind__(self, func: T.Any) -> ReaderT:  #26 (line in Coconut source)
        return ReaderT(Bind(self, func))  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    def __fail__(msg: str) -> ReaderT:  #29 (line in Coconut source)
        from prelude.base.classes import fail  #30 (line in Coconut source)
        return ReaderT(lambda _: fail(msg))  #31 (line in Coconut source)


    @staticmethod  #33 (line in Coconut source)
    def __empty__() -> ReaderT:  #34 (line in Coconut source)
        return ReaderT(lambda _: empty)  #34 (line in Coconut source)


    def __alt__(self, other: ReaderT) -> ReaderT:  #36 (line in Coconut source)
        return ReaderT(lambda r: alt(runReaderT(self, r), runReaderT(other, r)))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    def __lift__(m: T.Any) -> ReaderT:  #39 (line in Coconut source)
        return ReaderT(lambda _: m)  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ReaderT:  #42 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT.__lift__)(liftIO(io))  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __reader__(func: T.Any) -> ReaderT:  #45 (line in Coconut source)
        return ReaderT(lambda r: pure(func(r)))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __local__(self, func: T.Any) -> ReaderT:  #47 (line in Coconut source)
        return _coconut_tail_call_of(local)(func, self)  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __controlT__(func: T.Any) -> ReaderT:  #50 (line in Coconut source)
        return ReaderT(lambda r: func(_coconut_complex_partial(runReaderT, {1: r}, 2, ())))  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    @_coconut_tco  #53 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #53 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #53 (line in Coconut source)


    def __repr__(self) -> str:  #55 (line in Coconut source)
        return "<ReaderT>"  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

_nullReaderT: ReaderT = ReaderT(lambda _: pure(None))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def asReaderT(m: T.Any) -> ReaderT:  #61 (line in Coconut source)
    """
    asReaderT :: ReaderT r m a -> ReaderT r m a
    -- resolves placeholders like pure(x) and lift(m) to ReaderT
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullReaderT)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asReaderT)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _run(m: ReaderT, env: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #69 (line in Coconut source)
    while True:  #69 (line in Coconut source)
        _coconut_match_to_0 = m.action  #70 (line in Coconut source)
        _coconut_match_check_0 = False  #70 (line in Coconut source)
        _coconut_match_set_name_inner = _coconut_sentinel  #70 (line in Coconut source)
        _coconut_match_set_name_cont = _coconut_sentinel  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            inner = _coconut_sentinel  #70 (line in Coconut source)
            cont = _coconut_sentinel  #70 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind):  #70 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  #70 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #70 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #70 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #70 (line in Coconut source)
                _coconut_match_check_0 = True  #70 (line in Coconut source)
        if _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_set_name_inner is not _coconut_sentinel:  #70 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #70 (line in Coconut source)
            if _coconut_match_set_name_cont is not _coconut_sentinel:  #70 (line in Coconut source)
                cont = _coconut_match_set_name_cont  #70 (line in Coconut source)
        if _coconut_match_check_0:  #70 (line in Coconut source)
            try:  #71 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #71 (line in Coconut source)
            except _coconut.NameError:  #71 (line in Coconut source)
                _coconut_tre_check_0 = False  #71 (line in Coconut source)
            if _coconut_tre_check_0:  #71 (line in Coconut source)
                (m, env, conts,) = (asReaderT(inner), env, (cont, conts),)  #71 (line in Coconut source)
                continue  #71 (line in Coconut source)
            else:  #71 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(inner), env, (cont, conts))  #71 (line in Coconut source)

        result = m.action(env)  #72 (line in Coconut source)
        if not conts:  #73 (line in Coconut source)
            return result  #74 (line in Coconut source)
        next_cont, rest = conts  #75 (line in Coconut source)
        _coconut_match_to_1 = result  #76 (line in Coconut source)
        _coconut_match_check_1 = False  #76 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            a = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                _coconut_match_check_1 = True  #76 (line in Coconut source)
        if _coconut_match_check_1:  #76 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #76 (line in Coconut source)
                a = _coconut_match_set_name_a  #76 (line in Coconut source)
        if _coconut_match_check_1:  #76 (line in Coconut source)
            try:  #77 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #77 (line in Coconut source)
            except _coconut.NameError:  #77 (line in Coconut source)
                _coconut_tre_check_0 = False  #77 (line in Coconut source)
            if _coconut_tre_check_0:  #77 (line in Coconut source)
                (m, env, conts,) = (asReaderT(next_cont(a)), env, rest,)  #77 (line in Coconut source)
                continue  #77 (line in Coconut source)
            else:  #77 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(next_cont(a)), env, rest)  #77 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda a: _run(asReaderT(next_cont(a)), env, rest)))  #78 (line in Coconut source)
        return None  #69 (line in Coconut source)


_coconut_recursive_func_0 = _run  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #69 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def runReaderT(m: T.Any, env: T.Any) -> T.Any:  #81 (line in Coconut source)
    """
    runReaderT :: ReaderT r m a -> r -> m a
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asReaderT(m), env, ())  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderT)  #81 (line in Coconut source)


def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderT:  #88 (line in Coconut source)
    """
    reader :: Monad m => (r -> a) -> ReaderT r m a
    """  #91 (line in Coconut source)
    return ReaderT(lambda r: pure(func(r)))  #92 (line in Coconut source)


#: ask :: Monad m => ReaderT r m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #88 (line in Coconut source)


ask: ReaderT = ReaderT(lambda r: pure(r))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderT:  #99 (line in Coconut source)
    """
    asks :: Monad m => (r -> a) -> ReaderT r m a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(reader)(func)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #99 (line in Coconut source)


def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #106 (line in Coconut source)
    """
    local :: (r -> r) -> ReaderT r m a -> ReaderT r m a
    """  #109 (line in Coconut source)
    return ReaderT(lambda r: runReaderT(m, func(r)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #106 (line in Coconut source)


withReaderT = local  #113 (line in Coconut source)


def mapReaderT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #116 (line in Coconut source)
    """
    mapReaderT :: (m a -> n b) -> ReaderT r m a -> ReaderT r n b
    """  #119 (line in Coconut source)
    return ReaderT(lambda r: func(runReaderT(m, r)))  #120 (line in Coconut source)


# Reader r = ReaderT r Identity (Control.Monad.Reader has a faster Reader type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReaderT)  #116 (line in Coconut source)


Reader = ReaderT  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def runReader(m: T.Any, env: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    runReader :: Reader r a -> r -> a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runReaderT(m, env))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def mapReader(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #135 (line in Coconut source)
    """
    mapReader :: (a -> b) -> Reader r a -> Reader r b
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(mapReaderT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReader)  #135 (line in Coconut source)


withReader = withReaderT  #142 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (ReaderT m) a b
#: -- where a' is what the inner monad returns for an a
liftCallCC = _coconut_partial(_lift_callCC, ReaderT)  #149 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (ReaderT m) a
liftCatch = _coconut_partial(_lift_catch, ReaderT)  #152 (line in Coconut source)


__all__ = ["ReaderT", "asReaderT", "runReaderT", "reader", "ask", "asks", "local", "withReaderT", "mapReaderT", "Reader", "runReader", "mapReader", "withReader", "liftCallCC", "liftCatch"]  #155 (line in Coconut source)
