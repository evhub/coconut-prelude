#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0b3800d

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
    if (_coconut.isinstance)(key, tuple):  #30 (line in Coconut source)
        return f"{nameOf(key[1])} (labeled {nameOf(key[0])})"  #29 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(key, "__name__", repr(key))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameOf)  #26 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def lookupEffect(key: _Key, env: Env) -> T.Any:  #35 (line in Coconut source)
    """What an effect has in the environment, which it has to be in."""  #36 (line in Coconut source)
    if key in env:  #37 (line in Coconut source)
        return env[key]  #37 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #37 (line in Coconut source)
        f"There is no handler for {nameOf(key)} in the context"  #38 (line in Coconut source)
        + (" (is there a runEff?)" if key is IOE else ""))  #39 (line in Coconut source)


# The monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupEffect)  #35 (line in Coconut source)


def _throw(exc: BaseException) -> T.NoReturn:  #46 (line in Coconut source)
    raise exc  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #46 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_Eff(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('unEff',)  #50 (line in Coconut source)
        def __new__(cls, unEff: '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def unEff(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_Eff(_coconut.NamedTuple("Eff", [("unEff", '_coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class Eff(_coconut_data_fields_Eff[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """
    newtype Eff (es :: [Effect]) a
    -- actions with effects. Which ones isn't part of the type here, so using
    --  one that nothing handles is an error when it's run
    """  #55 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('unEff',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        unEff: _coconut.typing.Union[(_coconut.typing.Callable[[Env], _coconut_typevar_A_0]), Bind]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEff,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #50 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #50 (line in Coconut source)
        __iter_getitem__ = None  #50 (line in Coconut source)

    @staticmethod  #57 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Eff[_coconut_typevar_B_0]:  #58 (line in Coconut source)
        return Eff(const(x))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Eff[_coconut_typevar_B_1]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: Eff(lambda _: func(x)))  #60 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Action[_coconut_typevar_B_2]]) -> Eff[_coconut_typevar_B_2]:  #62 (line in Coconut source)
        return Eff(Bind(self, func))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __liftIO__(io: IO[T.Any]) -> Eff[T.Any]:  #65 (line in Coconut source)
        return Eff(  #65 (line in Coconut source)
            lambda env: (lambda _: unIO(io))(lookupEffect(IOE, env)))  #66 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __fail__(msg: str) -> Eff[T.Any]:  #70 (line in Coconut source)
        from prelude.Effectful.Fail import _fail  #71 (line in Coconut source)
        return _coconut_tail_call_of(_fail)(msg)  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __empty__() -> Eff[T.Any]:  #75 (line in Coconut source)
        from prelude.Effectful.NonDet import emptyEff  #76 (line in Coconut source)
        return emptyEff  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_3]) -> Eff[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #79 (line in Coconut source)
        from prelude.Effectful.NonDet import plusEff  #80 (line in Coconut source)
        return _coconut_tail_call_of(plusEff)(self, other)  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    def __mempty__() -> Eff[T.Any]:  #84 (line in Coconut source)
        return Eff(const(mempty))  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __mappend__(  #86 (line in Coconut source)
        self, other: Action[_coconut_typevar_B_4]) -> Eff[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #86 (line in Coconut source)
            mappend, self, other)  #87 (line in Coconut source)


    @staticmethod  #90 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def __withRunInIO__(  #91 (line in Coconut source)
        inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]  #92 (line in Coconut source)
        ) -> Eff[T.Any]:  #93 (line in Coconut source)
        return _coconut_tail_call_of(withSeqEffToIO)(inner)  #93 (line in Coconut source)


    @staticmethod  #95 (line in Coconut source)
    def __throwM__(exc: BaseException) -> Eff[T.Any]:  #96 (line in Coconut source)
        return Eff(lambda _: _throw(exc))  #96 (line in Coconut source)

    # (which is how exceptions are caught, and masked)

    @staticmethod  #99 (line in Coconut source)
    def __controlT__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], T.Any]) -> Eff[T.Any]:  #100 (line in Coconut source)
        return Eff(  #101 (line in Coconut source)
            lambda env: unIO(  #102 (line in Coconut source)
                func(lambda m: IO(lambda: runIn(env, m)))))  #103 (line in Coconut source)


    @staticmethod  #107 (line in Coconut source)
    @_coconut_tco  #108 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #108 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #108 (line in Coconut source)


    def __repr__(self) -> str:  #110 (line in Coconut source)
        return "<Eff>"  #110 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEff',))  #110 (line in Coconut source)

_nullEff: Eff[T.Any] = Eff(const(None))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #140 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #142 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #144 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #146 (line in Coconut source)
class Effect(Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #116 (line in Coconut source)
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
    """  #134 (line in Coconut source)

    def __operation__(self) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #136 (line in Coconut source)
        """Which effect this is an operation of, and what to give its handler."""  #137 (line in Coconut source)
        return (effectOf(type(self)), self)  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Action[_coconut_typevar_B_5]]) -> Eff[_coconut_typevar_B_5]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__bind__)(func)  #140 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_6]) -> Eff[_coconut_typevar_B_6]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__fmap__)(func)  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __alt__(self, other: Action[_coconut_typevar_B_7]) -> Eff[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_7]]:  #144 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__alt__)(other)  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __mappend__(self,  #146 (line in Coconut source)
        other: Action[_coconut_typevar_B_8]) -> Eff[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_8]]:  #147 (line in Coconut source)
        return _coconut_tail_call_of(send(self).__mappend__)(  #146 (line in Coconut source)
            other)  #147 (line in Coconut source)

    # (what an action that starts with an operation goes on with is an Eff)

    __pure__ = staticmethod(Eff.__pure__)  #151 (line in Coconut source)
    __liftIO__ = staticmethod(Eff.__liftIO__)  #152 (line in Coconut source)
    __fail__ = staticmethod(Eff.__fail__)  #153 (line in Coconut source)
    __empty__ = staticmethod(Eff.__empty__)  #154 (line in Coconut source)
    __mempty__ = staticmethod(Eff.__mempty__)  #155 (line in Coconut source)
    __throwM__ = staticmethod(Eff.__throwM__)  #156 (line in Coconut source)
    __withRunInIO__ = staticmethod(Eff.__withRunInIO__)  #157 (line in Coconut source)
    __controlT__ = staticmethod(Eff.__controlT__)  #158 (line in Coconut source)
    __resultT__ = staticmethod(Eff.__resultT__)  #159 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #159 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #159 (line in Coconut source)

class IOE(Effect[T.Any]):  #162 (line in Coconut source)
    """
    data IOE :: Effect
    -- running arbitrary IO actions, with liftIO
    """  #166 (line in Coconut source)


#: what the functions that run actions take: an action, or one operation
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #170 (line in Coconut source)
if TYPE_CHECKING:  #170 (line in Coconut source)
    Action = _coconut.TypeAliasType("Action", '_coconut.typing.Union[Eff[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    Action = _coconut_type_alias('Action', '_coconut.typing.Union[Eff[_coconut_typevar_A_2], Effect[_coconut_typevar_A_2]]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #170 (line in Coconut source)



@_coconut_tco  #173 (line in Coconut source)
def asEff(m: T.Any) -> Eff[T.Any]:  #173 (line in Coconut source)
    """An action as an Eff, resolving placeholders such as pure(x), and sending operations."""  #174 (line in Coconut source)
    if (_coconut.isinstance)(m, Effect):  #175 (line in Coconut source)
        return _coconut_tail_call_of(send)(m)  #175 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullEff)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asEff)  #173 (line in Coconut source)


def _step(action: _coconut.typing.Callable[[Env], T.Any], env: Env) -> (_coconut.typing.Tuple[T.Any, Env]):  #178 (line in Coconut source)
    return (action(env), env)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #178 (line in Coconut source)


def runIn(env: Env, m: T.Any) -> T.Any:  #181 (line in Coconut source)
    """The result of an action, given its environment."""  #182 (line in Coconut source)
    return drive(asEff(m), _step, env, asEff)[0]  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runIn)  #181 (line in Coconut source)


def changingEnv(change: _coconut.typing.Callable[[Env], Env], m: T.Any) -> Eff[T.Any]:  #186 (line in Coconut source)
    """An action, run in a different environment."""  #187 (line in Coconut source)
    return Eff(lambda env: runIn(change(env), m))  #188 (line in Coconut source)


# Running:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(changingEnv)  #186 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def runEff(m: Action[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #194 (line in Coconut source)
    """
    runEff :: HasCallStack => Eff '[IOE] a -> IO a
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: runIn(_coconut_frozendict({IOE: ()}), m))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEff)  #194 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #201 (line in Coconut source)

@_coconut_tco  #205 (line in Coconut source)
def runPureEff(m: Action[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #201 (line in Coconut source)
    """
    runPureEff :: HasCallStack => Eff '[] a -> a
    -- for actions that don't need IOE
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(runIn)(_coconut_frozendict(), m)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPureEff)  #201 (line in Coconut source)


def withSeqEffToIO(inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]) -> Eff[T.Any]:  #209 (line in Coconut source)
    """
    withSeqEffToIO :: (HasCallStack, IOE :> es) => ((forall r. Eff es r -> IO r) -> IO a) -> Eff es a
    -- inner is given a function that turns Eff actions into IO, such as for
    --  forkIO. The state of the effects is shared with them, even between
    --  threads
    """  #215 (line in Coconut source)
    return Eff(  #216 (line in Coconut source)
        lambda env: (lambda _: unIO(  #217 (line in Coconut source)
            asIO(inner(lambda m: IO(lambda: runIn(env, m))))))(  #218 (line in Coconut source)
        lookupEffect(IOE, env)))  #217 (line in Coconut source)


# Static dispatch:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeqEffToIO)  #209 (line in Coconut source)


def unsafeEff(func: _coconut.typing.Callable[[Env], IO[T.Any]]) -> Eff[T.Any]:  #226 (line in Coconut source)
    """
    unsafeEff :: (Env es -> IO a) -> Eff es a
    """  #229 (line in Coconut source)
    return Eff(lambda env: unIO(asIO(func(env))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeEff)  #226 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #233 (line in Coconut source)

def unsafeEff_(io: IO[_coconut_typevar_A_5]) -> Eff[_coconut_typevar_A_5]:  #233 (line in Coconut source)
    """
    unsafeEff_ :: IO a -> Eff es a
    -- runs an IO action, even without IOE
    """  #237 (line in Coconut source)
    return Eff(lambda _: unIO(io))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeEff_)  #233 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def getStaticRep(effect: _Key) -> Eff[T.Any]:  #241 (line in Coconut source)
    """
    getStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => Eff es (StaticRep e)
    -- the value that a static effect has
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: readIORef(lookupEffect(effect, env)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStaticRep)  #241 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def putStaticRep(effect: _Key, rep: T.Any) -> Eff[T.Any]:  #249 (line in Coconut source)
    """
    putStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => StaticRep e -> Eff es ()
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: writeIORef(lookupEffect(effect, env), rep))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStaticRep)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def stateStaticRep(effect: _Key, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> Eff[T.Any]:  #256 (line in Coconut source)
    """
    stateStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> (a, StaticRep e)) -> Eff es a
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda env: atomicModifyIORef(lookupEffect(effect, env), _coconut_base_compose(func, (swap, 0, False))))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateStaticRep)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def stateStaticRepM(effect: _Key, func: _coconut.typing.Callable[[T.Any], Eff[(_coconut.typing.Tuple[T.Any, T.Any])]]) -> Eff[T.Any]:  #263 (line in Coconut source)
    """
    stateStaticRepM :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> Eff es (a, StaticRep e)) -> Eff es a
    """  #266 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_lambda_0 = (  #268 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #267 (line in Coconut source)
            putStaticRep(effect, new).__fmap__(const(result)))) for  #268 (line in Coconut source)
            [result, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #267 (line in Coconut source)
    else:  #267 (line in Coconut source)
        @_coconut_tco  #267 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #267 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                _coconut_match_set_name_result = _coconut.unmatched  #267 (line in Coconut source)
                _coconut_match_set_name_new = _coconut.unmatched  #267 (line in Coconut source)
                result = _coconut.unmatched  #267 (line in Coconut source)
                new = _coconut.unmatched  #267 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, new))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #267 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, new))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_0[0]  #267 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_match_temp_0[1]  #267 (line in Coconut source)
            if _coconut_match_kwargs:  #267 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((result, new))', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)
            result = _coconut_match_set_name_result  #267 (line in Coconut source)
            new = _coconut_match_set_name_new  #267 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #267 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, new))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
            return _coconut_tail_call_of(putStaticRep(effect, new).__fmap__)(const(result))  #268 (line in Coconut source)

    return _coconut_tail_call_of(getStaticRep(effect).__bind__(func).__bind__)(((lambda _coconut_lambda_arg_0: ([((  #267 (line in Coconut source)
        putStaticRep(effect, new).__fmap__(const(result)))) for  #268 (line in Coconut source)
        [result, new] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateStaticRepM)  #263 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def localStaticRep(effect: _Key, func: _coconut.typing.Callable[[T.Any], T.Any], m: Action[T.Any]) -> Eff[T.Any]:  #272 (line in Coconut source)
    """
    localStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, e :> es) => (StaticRep e -> StaticRep e) -> Eff es a -> Eff es a
    -- with a different value, only during m
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(getStaticRep(effect).__bind__)(lambda rep: evalStaticRep(effect, func(rep), m))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localStaticRep)  #272 (line in Coconut source)


def runStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[(_coconut.typing.Tuple[T.Any, T.Any])]:  #280 (line in Coconut source)
    """
    runStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es (a, StaticRep e)
    -- handles a static effect, given the value that it starts with
    """  #284 (line in Coconut source)
    return Eff(lambda env: _run_with(unIO(newIORef(rep)), effect, m, env))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStaticRep)  #280 (line in Coconut source)


def _run_with(ref: IORef[T.Any], effect: _Key, m: T.Any, env: Env) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #288 (line in Coconut source)
    result = runIn(_coconut_frozendict({**env, effect: ref}), m)  #289 (line in Coconut source)
    return (result, unIO(readIORef(ref)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_with)  #288 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def evalStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #293 (line in Coconut source)
    """
    evalStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es a
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(runStaticRep(effect, rep, m).__fmap__)(_coconut.operator.itemgetter((0)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalStaticRep)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def execStaticRep(effect: _Key, rep: T.Any, m: Action[T.Any]) -> Eff[T.Any]:  #300 (line in Coconut source)
    """
    execStaticRep :: (HasCallStack, DispatchOf e ~ Static sideEffects, MaybeIOE sideEffects es) => StaticRep e -> Eff (e : es) a -> Eff es (StaticRep e)
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(runStaticRep(effect, rep, m).__fmap__)(_coconut.operator.itemgetter((1)))  #304 (line in Coconut source)


# Dynamic dispatch:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execStaticRep)  #300 (line in Coconut source)


class LocalEnv(_coconut.NamedTuple("LocalEnv", [("localEnv", 'Env')])):  #310 (line in Coconut source)
    """
    newtype LocalEnv (localEs :: [Effect]) (handlerEs :: [Effect])
    -- the environment that an operation was sent from, which the actions
    --  inside it (as in one like Local(change, action)) have to be run in
    """  #315 (line in Coconut source)

    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('localEnv',)  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        localEnv: Env  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (localEnv,) = _coconut.data_field_getters(1)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)

    def __repr__(self) -> str:  #317 (line in Coconut source)
        return "<LocalEnv>"  #317 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('localEnv',))  #317 (line in Coconut source)

if TYPE_CHECKING:  #320 (line in Coconut source)
    EffectHandler = _coconut.TypeAliasType("EffectHandler", '_coconut.typing.Callable[[LocalEnv, T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    EffectHandler = _coconut_type_alias('EffectHandler', '_coconut.typing.Callable[[LocalEnv, T.Any], T.Any]', _coconut.globals())  #320 (line in Coconut source)



class Handler(_coconut.NamedTuple("Handler", [("handlerEnv", 'Env'), ("handle", 'EffectHandler')])):  #323 (line in Coconut source)
    """A handler, and the environment it was made in, which it runs in."""  #324 (line in Coconut source)


    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('handlerEnv', 'handle')  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        handlerEnv: Env  #323 (line in Coconut source)
        handle: EffectHandler  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerEnv, handle,) = _coconut.data_field_getters(2)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerEnv', 'handle'))  #323 (line in Coconut source)

@memoize()  #327 (line in Coconut source)
@_coconut_lazy_annotated  #328 (line in Coconut source)
def effectOf(op: type) -> type:  #328 (line in Coconut source)
    """The effect that a type of operation is one of."""  #329 (line in Coconut source)
    return next((cls for cls in op.__mro__ if Effect in cls.__bases__), op)  #330 (line in Coconut source)



@_coconut_tco  #333 (line in Coconut source)
def sendFrom(env: Env, local: LocalEnv, op: Effect[T.Any]) -> T.Any:  #333 (line in Coconut source)
    """The result of an operation, handled as it is in env, though it was sent from local."""  #334 (line in Coconut source)
    key, operation = op.__operation__()  #335 (line in Coconut source)
    handler: Handler = lookupEffect(key, env)  #336 (line in Coconut source)
    return _coconut_tail_call_of(runIn)(handler.handlerEnv, handler.handle(local, operation))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFrom)  #333 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #340 (line in Coconut source)

def send(op: Effect[_coconut_typevar_A_6]) -> Eff[_coconut_typevar_A_6]:  #340 (line in Coconut source)
    """
    send :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => e (Eff es) a -> Eff es a
    -- performs an operation. (Operations are also actions themselves.)
    """  #344 (line in Coconut source)
    return Eff(lambda env: sendFrom(env, LocalEnv(env), op))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #340 (line in Coconut source)


def keyOf(effect: T.Any) -> _Key:  #348 (line in Coconut source)
    """An effect's key, given it with or without its type arguments."""  #349 (line in Coconut source)
    return effect if (_coconut.isinstance)(effect, tuple) else type_parts(effect)[0]  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyOf)  #348 (line in Coconut source)


__all__ = [  #353 (line in Coconut source)
    "Action",  #354 (line in Coconut source)
    "Env",  #355 (line in Coconut source)
    "nameOf",  #356 (line in Coconut source)
    "lookupEffect",  #357 (line in Coconut source)
    "Eff",  #358 (line in Coconut source)
    "Effect",  #359 (line in Coconut source)
    "IOE",  #360 (line in Coconut source)
    "asEff",  #361 (line in Coconut source)
    "runIn",  #362 (line in Coconut source)
    "changingEnv",  #363 (line in Coconut source)
    "runEff",  #364 (line in Coconut source)
    "runPureEff",  #365 (line in Coconut source)
    "withSeqEffToIO",  #366 (line in Coconut source)
    "unsafeEff",  #367 (line in Coconut source)
    "unsafeEff_",  #368 (line in Coconut source)
    "getStaticRep",  #369 (line in Coconut source)
    "putStaticRep",  #370 (line in Coconut source)
    "stateStaticRep",  #371 (line in Coconut source)
    "stateStaticRepM",  #372 (line in Coconut source)
    "localStaticRep",  #373 (line in Coconut source)
    "runStaticRep",  #374 (line in Coconut source)
    "evalStaticRep",  #375 (line in Coconut source)
    "execStaticRep",  #376 (line in Coconut source)
    "LocalEnv",  #377 (line in Coconut source)
    "EffectHandler",  #378 (line in Coconut source)
    "Handler",  #379 (line in Coconut source)
    "effectOf",  #380 (line in Coconut source)
    "sendFrom",  #381 (line in Coconut source)
    "send",  #382 (line in Coconut source)
    "keyOf"]  #383 (line in Coconut source)
