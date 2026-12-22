#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xef5df0bb

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../../../prelude-source/Control/Monad/Reader/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Reader: the Reader monad.

Reader computations are run by a stack-safe trampoline. Note that plain
functions are also Reader monads (with the same instances), so
Reader(f) is mostly useful for readability and for ask/local.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.classes import Generalizable  #11 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)
from prelude.base.trampoline import advance  #12 (line in Coconut source)
from prelude.base.trampoline import drive  #12 (line in Coconut source)
from prelude.base.trampoline import resumed  #12 (line in Coconut source)
from prelude.base.types import _Knot  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import mapReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import withReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Reader(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('action',)  #17 (line in Coconut source)
        def __new__(cls, action: '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind]'):  #17 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def action(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Reader(_coconut.typing.NamedTuple("Reader", [("action", '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Reader(_coconut_data_fields_Reader[_coconut_typevar_R_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #17 (line in Coconut source)
    """
    newtype Reader r a = Reader {runReader :: r -> a}
    -- Reader(func) wraps a function from an environment to a result; run
    --  it with runReader(m, env)
    """  #22 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('action',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        action: _coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> Reader[T.Any, T.Any]:  #24 (line in Coconut source)
        return Reader(lambda _: x)  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Reader[_coconut_typevar_R_0, _coconut_typevar_B_0]:  #26 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: Reader(lambda _: func(x)))  #27 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Reader[_coconut_typevar_R_0, _coconut_typevar_B_1]]) -> Reader[_coconut_typevar_R_0, _coconut_typevar_B_1]:  #29 (line in Coconut source)
        return Reader(Bind(self, func))  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    def __reader__(func: T.Any) -> Reader:  #33 (line in Coconut source)
        return Reader(func)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __local__(self, func: T.Any) -> Reader:  #35 (line in Coconut source)
        return _coconut_tail_call_of(local)(func, self)  #35 (line in Coconut source)


    @staticmethod  #37 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> Reader:  #38 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        def action(r: T.Any) -> T.Any:  #39 (line in Coconut source)
            knot = _Knot()  #40 (line in Coconut source)
            return _coconut_tail_call_of(knot.tie)(runReader(func(knot), r))  #41 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, {"T": lambda: T})  #39 (line in Coconut source)


        return Reader(action)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def generalize(self) -> T.Any:  #45 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import reader as any_reader  #46 (line in Coconut source)
        return _coconut_tail_call_of((bind))(any_reader(lambda r: advance(self, _run_step, r)[0]), resumed)  #47 (line in Coconut source)


    def __repr__(self) -> str:  #49 (line in Coconut source)
        return "<Reader>"  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #49 (line in Coconut source)

_nullReader: Reader = Reader(lambda _: None)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def asReader(m: T.Any) -> Reader:  #55 (line in Coconut source)
    """
    asReader :: Reader r a -> Reader r a
    -- resolves placeholders like pure(x) to Reader
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, _nullReader)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asReader)  #55 (line in Coconut source)


def _run_step(func: T.Any, env: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #63 (line in Coconut source)
    return (func(env), env)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_step)  #63 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)

def reader(func: _coconut.typing.Callable[[_coconut_typevar_R_1], _coconut_typevar_A_1]) -> Reader[_coconut_typevar_R_1, _coconut_typevar_A_1]:  #66 (line in Coconut source)
    """
    reader :: (r -> a) -> Reader r a
    """  #69 (line in Coconut source)
    return Reader(func)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #66 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #73 (line in Coconut source)

def runReader(m: Reader[_coconut_typevar_R_2, _coconut_typevar_A_2], env: _coconut_typevar_R_2) -> _coconut_typevar_A_2:  #73 (line in Coconut source)
    """
    runReader :: Reader r a -> r -> a
    """  #76 (line in Coconut source)
    return drive(asReader(m), _run_step, env, asReader)[0]  #77 (line in Coconut source)


#: ask :: Reader r r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #73 (line in Coconut source)


ask: Reader[T.Any, T.Any] = Reader(lambda env: env)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

def asks(func: _coconut.typing.Callable[[_coconut_typevar_R_3], _coconut_typevar_A_3]) -> Reader[_coconut_typevar_R_3, _coconut_typevar_A_3]:  #84 (line in Coconut source)
    """
    asks :: (r -> a) -> Reader r a
    """  #87 (line in Coconut source)
    return Reader(func)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #84 (line in Coconut source)


_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #91 (line in Coconut source)

def local(func: _coconut.typing.Callable[[_coconut_typevar_R_4], _coconut_typevar_R_4], m: Reader[_coconut_typevar_R_4, _coconut_typevar_A_4]) -> Reader[_coconut_typevar_R_4, _coconut_typevar_A_4]:  #91 (line in Coconut source)
    """
    local :: (r -> r) -> Reader r a -> Reader r a
    -- runs m in an environment modified by func
    """  #95 (line in Coconut source)
    return Reader(lambda env: runReader(m, func(env)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #91 (line in Coconut source)


withReader = local  #99 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def mapReader(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_2], m: Reader[_coconut_typevar_R_5, _coconut_typevar_A_5]) -> Reader[_coconut_typevar_R_5, _coconut_typevar_B_2]:  #102 (line in Coconut source)
    """
    mapReader :: (a -> b) -> Reader r a -> Reader r b
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(m.__fmap__)(func)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReader)  #102 (line in Coconut source)


__all__ = ["Reader", "asReader", "reader", "runReader", "ask", "asks", "local", "withReader", "ReaderT", "runReaderT", "mapReaderT", "withReaderT", "mapReader"]  #109 (line in Coconut source)
