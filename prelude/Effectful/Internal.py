#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ad63318

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Effectful/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.Internal: the Eff monad, its environment of effects, and how the
operations of dynamically dispatched effects find their handlers.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.classes import mempty  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import asIO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #10 (line in Coconut source)
from prelude.base.trampoline import drive  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import swap  #12 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #13 (line in Coconut source)
from prelude.util import type_parts  #14 (line in Coconut source)


# The environment:

#: which effect something in the environment is for: a class, or a (label, class)
if TYPE_CHECKING:  #20 (line in Coconut source)
    _Key = _coconut.TypeAliasType("_Key", 'T.Any')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Key = _coconut_type_alias('_Key', 'T.Any', _coconut.globals())  #20 (line in Coconut source)


#: what every effect in scope has: an IORef with its state if it's static, or its Handler if it's dynamic
if TYPE_CHECKING:  #23 (line in Coconut source)
    Env = _coconut.TypeAliasType("Env", 'T.Mapping[_Key, T.Any]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Env = _coconut_type_alias('Env', 'T.Mapping[_Key, T.Any]', _coconut.globals())  #23 (line in Coconut source)



@_coconut_tco  #26 (line in Coconut source)
def nameOf(key: _Key) -> str:  #26 (line in Coconut source)
    """An effect's name, for errors."""  #27 (line in Coconut source)
    if (isinstance)(key, tuple):  #28 (line in Coconut source)
        return f"{nameOf(key[1])} (labeled {nameOf(key[0])})"  #28 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(key, "__name__", repr(key))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOf)  #26 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def lookupEffect(key: _Key, env: Env) -> T.Any:  #31 (line in Coconut source)
    """What an effect has in the environment, which it has to be in."""  #32 (line in Coconut source)
    if key in env:  #33 (line in Coconut source)
        return env[key]  #33 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #33 (line in Coconut source)
        f"There is no handler for {nameOf(key)} in the context"  #34 (line in Coconut source)
        + (" (is there a runEff?)" if key is IOE else ""))  #35 (line in Coconut source)


# The monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEffect)  #31 (line in Coconut source)


def _throw(exc: BaseException) -> T.NoReturn:  #42 (line in Coconut source)
    raise exc  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #42 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields_Eff(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __match_args__ = ('unEff',)  #46 (line in Coconut source)
        def __new__(cls, unEff: '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def unEff(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_Eff(_coconut.typing.NamedTuple("Eff", [("unEff", '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class Eff(_coconut_data_fields_Eff[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #46 (line in Coconut source)
    """
    newtype Eff (es :: [Effect]) a
    -- actions with effects. Which ones isn't part of the type here, so using
    --  one that nothing handles is an error when it's run
    """  #51 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('unEff',)  #46 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        unEff: _coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEff,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    @staticmethod  #53 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Eff[_coconut_typevar_B_0]:  #54 (line in Coconut source)
        return Eff(const(x))  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Eff[_coconut_typevar_B_1]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: Eff(lambda _: func(x)))  #56 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Action[_coconut_typevar_B_2]]) -> Eff[_coconut_typevar_B_2]:  #58 (line in Coconut source)
        return Eff(Bind(self, func))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> Eff[T.Any]:  #61 (line in Coconut source)
        return Eff(lambda env: (lambda _: unIO(io))(lookupEffect(IOE, env)))  #61 (line in Coconut source)


    @staticmethod  #63 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def __fail__(msg: str) -> Eff[T.Any]:  #64 (line in Coconut source)
        from prelude.Effectful.Fail import _fail  #65 (line in Coconut source)
        return _coconut_tail_call_of(_fail)(msg)  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __empty__() -> Eff[T.Any]:  #69 (line in Coconut source)
        from prelude.Effectful.NonDet import emptyEff  #70 (line in Coconut source)
        return emptyEff  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_3]) -> Eff[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #73 (line in Coconut source)
        from prelude.Effectful.NonDet import plusEff  #74 (line in Coconut source)
        return _coconut_tail_call_of(plusEff)(self, other)  #75 (line in Coconut source)


    @staticmethod  #77 (line in Coconut source)
    def __mempty__() -> Eff[T.Any]:  #78 (line in Coconut source)
        return Eff(const(mempty))  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __mappend__(self, other: Action[_coconut_typevar_B_4]) -> Eff[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def __withRunInIO__(inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]) -> Eff[T.Any]:  #83 (line in Coconut source)
        return _coconut_tail_call_of(withSeqEffToIO)(inner)  #83 (line in Coconut source)


    @staticmethod  #85 (line in Coconut source)
    def __throwM__(exc: BaseException) -> Eff[T.Any]:  #86 (line in Coconut source)
        return Eff(lambda _: _throw(exc))  #86 (line in Coconut source)

# (which is how exceptions are caught, and masked)

    @staticmethod  #89 (line in Coconut source)
    def __controlT__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], T.Any]) -> Eff[T.Any]:  #90 (line in Coconut source)
        return Eff(lambda env: unIO(func(lambda m: IO(lambda: runIn(env, m)))))  #91 (line in Coconut source)


    @staticmethod  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #94 (line in Coconut source)


    def __repr__(self) -> str:  #96 (line in Coconut source)
        return "<Eff>"  #96 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEff',))  #96 (line in Coconut source)

_nullEff: Eff[T.Any] = Eff(const(None))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #126 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #128 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #132 (line in Coconut source)
class Effect(Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #102 (line in Coconut source)
    """
    type Effect = (Type -> Type) -> Type -> Type
    -- the base class of effects. A dynamically dispatched one has operations,
    --  each a data type that says what it results in:

        class FileSystem[A](Effect[A]):
            '''Reading and writing files.'''

        data ReadFile(path: str) from FileSystem[str]
        data WriteFile(path: str, contents: str) from FileSystem[Unit]

    --  which are actions, so there's no need to write functions that send them:

        @do
        async def copy(old: str, new: str) -> Eff[Unit]:
            contents = await ReadFile(old)
            return send(WriteFile(new, contents))
    """  #120 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #122 (line in Coconut source)
        """Which effect this is an operation of, and what to give its handler."""  #123 (line in Coconut source)
        return (effectOf(type(self)), self)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Action[_coconut_typevar_B_5]]) -> Eff[_coconut_typevar_B_5]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__bind__)(func)  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_6]) -> Eff[_coconut_typevar_B_6]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__fmap__)(func)  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_7]) -> Eff[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #130 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__alt__)(other)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __mappend__(self, other: Action[_coconut_typevar_B_8]) -> Eff[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_8]]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__mappend__)(other)  #132 (line in Coconut source)

# (what an action that starts with an operation goes on with is an Eff)

    __pure__ = staticmethod(Eff.__pure__)  #135 (line in Coconut source)
    __liftIO__ = staticmethod(Eff.__liftIO__)  #136 (line in Coconut source)
    __fail__ = staticmethod(Eff.__fail__)  #137 (line in Coconut source)
    __empty__ = staticmethod(Eff.__empty__)  #138 (line in Coconut source)
    __mempty__ = staticmethod(Eff.__mempty__)  #139 (line in Coconut source)
    __throwM__ = staticmethod(Eff.__throwM__)  #140 (line in Coconut source)
    __withRunInIO__ = staticmethod(Eff.__withRunInIO__)  #141 (line in Coconut source)
    __controlT__ = staticmethod(Eff.__controlT__)  #142 (line in Coconut source)
    __resultT__ = staticmethod(Eff.__resultT__)  #143 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

class IOE(Effect[T.Any]):  #146 (line in Coconut source)
    """
    data IOE :: Effect
    -- running arbitrary IO actions, with liftIO
    """  #150 (line in Coconut source)


#: what the functions that run actions take: an action, or one operation
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    Action = _coconut.TypeAliasType("Action", '_coconut.typing.Union[Eff[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    Action = _coconut_type_alias('Action', '_coconut.typing.Union[Eff[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #154 (line in Coconut source)



@_coconut_tco  #157 (line in Coconut source)
def asEff(m: T.Any) -> Eff[T.Any]:  #157 (line in Coconut source)
    """An action as an Eff, resolving placeholders such as pure(x), and sending operations."""  #158 (line in Coconut source)
    if (isinstance)(m, Effect):  #159 (line in Coconut source)
        return _coconut_tail_call_of(send)(m)  #159 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullEff)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asEff)  #157 (line in Coconut source)


def _step(action: _coconut.typing.Callable[[Env], T.Any], env: Env) -> (_coconut.typing.Tuple[T.Any, Env]):  #162 (line in Coconut source)
    return (action(env), env)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #162 (line in Coconut source)


def runIn(env: Env, m: T.Any) -> T.Any:  #165 (line in Coconut source)
    """The result of an action, given its environment."""  #166 (line in Coconut source)
    return drive(asEff(m), _step, env, asEff)[0]  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIn)  #165 (line in Coconut source)


def changingEnv(change: _coconut.typing.Callable[[Env], Env], m: T.Any) -> Eff[T.Any]:  #170 (line in Coconut source)
    """An action, run in a different environment."""  #171 (line in Coconut source)
    return Eff(lambda env: runIn(change(env), m))  #172 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changingEnv)  #170 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def runEff(m: Action[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #178 (line in Coconut source)
    """
    runEff :: HasCallStack => Eff '[IOE] a -> IO a
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: runIn(_coconut_frozendict({IOE: ()}), m))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEff)  #178 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def runPureEff(m: Action[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #185 (line in Coconut source)
    """
    runPureEff :: HasCallStack => Eff '[] a -> a
    -- for actions that don't need IOE
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(runIn)(_coconut_frozendict(), m)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPureEff)  #185 (line in Coconut source)


def withSeqEffToIO(inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]) -> Eff[T.Any]:  #193 (line in Coconut source)
    """
    withSeqEffToIO :: (HasCallStack, IOE :> es) => ((forall r. Eff es r -> IO r) -> IO a) -> Eff es a
    -- inner is given a function that turns Eff actions into IO, such as for
    --  forkIO. The state of the effects is shared with them, even between
    --  threads
    """  #199 (line in Coconut source)
    return Eff(lambda env: (lambda _: unIO(asIO(inner(lambda m: IO(lambda: runIn(env, m))))))(lookupEffect(IOE, env)))  #200 (line in Coconut source)


# Static dispatch:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeqEffToIO)  #193 (line in Coconut source)


def unsafeEff(func: _coconut.typing.Callable[[Env], IO[T.Any]]) -> Eff[T.Any]:  #206 (line in Coconut source)
    """
    unsafeEff :: (Env es -> IO a) -> Eff es a
    """  #209 (line in Coconut source)
    return Eff(lambda env: unIO(asIO(func(env))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeEff)  #206 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #213 (line in Coconut source)

def unsafeEff_(io: IO[_coconut_typevar_A_5]) -> Eff[_coconut_typevar_A_5]:  #213 (line in Coconut source)
    """
    unsafeEff_ :: IO a -> Eff es a
    -- runs an IO action, even without IOE
    """  #217 (line in Coconut source)
    return Eff(lambda _: unIO(io))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeEff_)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def getStaticRep(effect: _Key) -> Eff[T.Any]:  #221 (line in Coconut source)
    """
    getStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => Eff es (StaticRep e)
    -- the value that a static effect has
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: readIORef(lookupEffect(effect, env)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStaticRep)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def putStaticRep(effect: _Key, rep: T.Any) -> Eff[T.Any]:  #229 (line in Coconut source)
    """
    putStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => StaticRep e -> Eff es ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: writeIORef(lookupEffect(effect, env), rep))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStaticRep)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def stateStaticRep(effect: _Key, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> Eff[T.Any]:  #236 (line in Coconut source)
    """
    stateStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> (a, StaticRep e)) -> Eff es a
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: atomicModifyIORef(lookupEffect(effect, env), _coconut_base_compose(func, (swap, 0, False))))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateStaticRep)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def stateStaticRepM(effect: _Key, func: _coconut.typing.Callable[[T.Any], Eff[(_coconut.typing.Tuple[T.Any, T.Any])]]) -> Eff[T.Any]:  #243 (line in Coconut source)
    """
    stateStaticRepM :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> Eff es (a, StaticRep e)) -> Eff es a
    """  #246 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_lambda_0 = (  #248 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #247 (line in Coconut source)
            putStaticRep(effect, new).__fmap__(const(result)))) for  #248 (line in Coconut source)
            [result, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #247 (line in Coconut source)
    else:  #247 (line in Coconut source)
        @_coconut_tco  #247 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #247 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)
            _coconut_match_check_0 = False  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #247 (line in Coconut source)
                result = _coconut_sentinel  #247 (line in Coconut source)
                new = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
            if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #247 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #247 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_0[0]  #247 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_0[1]  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_0 = True  #247 (line in Coconut source)
            if _coconut_match_check_0:  #247 (line in Coconut source)
                result = _coconut_match_set_name_result  #247 (line in Coconut source)
                new = _coconut_match_set_name_new  #247 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #247 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'getStaticRep(effect).__bind__(func).__bind__(def ((result, new)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #247 (line in Coconut source)
            if _coconut_match_check_0 is False:  #247 (line in Coconut source)
                raise _coconut_FunctionMatchError('getStaticRep(effect).__bind__(func).__bind__(def ((result, new)) => (', _coconut_match_args, _coconut_match_kwargs)  #247 (line in Coconut source)
            return _coconut_tail_call_of(putStaticRep(effect, new).__fmap__)(const(result))  #248 (line in Coconut source)

    return _coconut_tail_call_of(getStaticRep(effect).__bind__(func).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #247 (line in Coconut source)
        putStaticRep(effect, new).__fmap__(const(result)))) for  #248 (line in Coconut source)
        [result, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateStaticRepM)  #243 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def localStaticRep(effect: _Key, func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[T.Any]) -> Eff[T.Any]:  #252 (line in Coconut source)
    """
    localStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> StaticRep e) -> Eff es a -> Eff es a
    -- with a different value, only during m
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(getStaticRep(effect).__bind__)(lambda rep: evalStaticRep(effect, func(rep), m))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localStaticRep)  #252 (line in Coconut source)


def runStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[(_coconut.typing.Tuple[T.Any, T.Any])]:  #260 (line in Coconut source)
    """
    runStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es (a, StaticRep e)
    -- handles a static effect, given the value that it starts with
    """  #264 (line in Coconut source)
    return Eff(lambda env: _run_with(unIO(newIORef(rep)), effect, m, env))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStaticRep)  #260 (line in Coconut source)


def _run_with(ref: IORef[T.Any], effect: _Key, m: T.Any, env: Env) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #268 (line in Coconut source)
    result = runIn(_coconut_frozendict({**env, effect: ref}), m)  #269 (line in Coconut source)
    return (result, unIO(readIORef(ref)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #268 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def evalStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #273 (line in Coconut source)
    """
    evalStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es a
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(runStaticRep(effect, rep, m).__fmap__)(_coconut.operator.itemgetter((0)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStaticRep)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def execStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #280 (line in Coconut source)
    """
    execStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es (StaticRep e)
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(runStaticRep(effect, rep, m).__fmap__)(_coconut.operator.itemgetter((1)))  #284 (line in Coconut source)


# Dynamic dispatch:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStaticRep)  #280 (line in Coconut source)


class LocalEnv(_coconut.typing.NamedTuple("LocalEnv", [("localEnv", 'Env')])):  #290 (line in Coconut source)
    """
    newtype LocalEnv (localEs :: [Effect]) (handlerEs :: [Effect])
    -- the environment that an operation was sent from, which the actions
    --  inside it (as in one like Local(change, action)) have to be run in
    """  #295 (line in Coconut source)

    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('localEnv',)  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        localEnv: Env  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localEnv,) = _coconut.data_field_getters(1)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)

    def __repr__(self) -> str:  #297 (line in Coconut source)
        return "<LocalEnv>"  #297 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localEnv',))  #297 (line in Coconut source)

if TYPE_CHECKING:  #300 (line in Coconut source)
    EffectHandler = _coconut.TypeAliasType("EffectHandler", '_coconut.typing.Callable[[LocalEnv, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    EffectHandler = _coconut_type_alias('EffectHandler', '_coconut.typing.Callable[[LocalEnv, T.Any], T.Any]', _coconut.globals())  #300 (line in Coconut source)



class Handler(_coconut.typing.NamedTuple("Handler", [("handlerEnv", 'Env'), ("handle", 'EffectHandler')])):  #303 (line in Coconut source)
    """A handler, and the environment it was made in, which it runs in."""  #304 (line in Coconut source)


    __slots__ = ()  #303 (line in Coconut source)
    _coconut_is_data = True  #303 (line in Coconut source)
    __match_args__ = ('handlerEnv', 'handle')  #303 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #303 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #303 (line in Coconut source)
    def __eq__(self, other):  #303 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #303 (line in Coconut source)
    def __hash__(self):  #303 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #303 (line in Coconut source)
    if not TYPE_CHECKING:  #303 (line in Coconut source)
        handlerEnv: Env  #303 (line in Coconut source)
        handle: EffectHandler  #303 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #303 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #303 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #303 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #303 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #303 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerEnv, handle,) = _coconut.data_field_getters(2)  #303 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #303 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerEnv', 'handle'))  #303 (line in Coconut source)

@memoize()  #307 (line in Coconut source)
def effectOf(op: type) -> type:  #308 (line in Coconut source)
    """The effect that a type of operation is one of."""  #309 (line in Coconut source)
    return next((cls for cls in op.__mro__ if Effect in cls.__bases__), op)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effectOf)  #307 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def sendFrom(env: Env, local: LocalEnv, op: Effect[T.Any]) -> T.Any:  #313 (line in Coconut source)
    """The result of an operation, handled as it is in env, though it was sent from local."""  #314 (line in Coconut source)
    key, operation = op.__operation__()  #315 (line in Coconut source)
    handler: Handler = lookupEffect(key, env)  #316 (line in Coconut source)
    return _coconut_tail_call_of(runIn)(handler.handlerEnv, handler.handle(local, operation))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFrom)  #313 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #320 (line in Coconut source)

def send(op: Effect[_coconut_typevar_A_6]) -> Eff[_coconut_typevar_A_6]:  #320 (line in Coconut source)
    """
    send :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => e (Eff es) a -> Eff es a
    -- performs an operation. (Operations are also actions themselves.)
    """  #324 (line in Coconut source)
    return Eff(lambda env: sendFrom(env, LocalEnv(env), op))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #320 (line in Coconut source)


def keyOf(effect: T.Any) -> _Key:  #328 (line in Coconut source)
    """An effect's key, given it with or without its type arguments."""  #329 (line in Coconut source)
    return effect if (isinstance)(effect, tuple) else type_parts(effect)[0]  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyOf)  #328 (line in Coconut source)


__all__ = [  #333 (line in Coconut source)
    "Action",  #334 (line in Coconut source)
    "Env",  #335 (line in Coconut source)
    "nameOf",  #336 (line in Coconut source)
    "lookupEffect",  #337 (line in Coconut source)
    "Eff",  #338 (line in Coconut source)
    "Effect",  #339 (line in Coconut source)
    "IOE",  #340 (line in Coconut source)
    "asEff",  #341 (line in Coconut source)
    "runIn",  #342 (line in Coconut source)
    "changingEnv",  #343 (line in Coconut source)
    "runEff",  #344 (line in Coconut source)
    "runPureEff",  #345 (line in Coconut source)
    "withSeqEffToIO",  #346 (line in Coconut source)
    "unsafeEff",  #347 (line in Coconut source)
    "unsafeEff_",  #348 (line in Coconut source)
    "getStaticRep",  #349 (line in Coconut source)
    "putStaticRep",  #350 (line in Coconut source)
    "stateStaticRep",  #351 (line in Coconut source)
    "stateStaticRepM",  #352 (line in Coconut source)
    "localStaticRep",  #353 (line in Coconut source)
    "runStaticRep",  #354 (line in Coconut source)
    "evalStaticRep",  #355 (line in Coconut source)
    "execStaticRep",  #356 (line in Coconut source)
    "LocalEnv",  #357 (line in Coconut source)
    "EffectHandler",  #358 (line in Coconut source)
    "Handler",  #359 (line in Coconut source)
    "effectOf",  #360 (line in Coconut source)
    "sendFrom",  #361 (line in Coconut source)
    "send",  #362 (line in Coconut source)
    "keyOf"]  #363 (line in Coconut source)
