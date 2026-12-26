#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x365c85a6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_envy_cache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of System.Envy and Data.Cache."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import Left  #7 (line in Coconut source)
from prelude import Maybe  #7 (line in Coconut source)
from prelude import Right  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #8 (line in Coconut source)
from prelude.Data.Monoid import Sum  #9 (line in Coconut source)
from prelude.System.Clock import Monotonic  #10 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #10 (line in Coconut source)
from prelude.System.Clock import getTime  #10 (line in Coconut source)
from prelude.System.Envy import EnvList  #11 (line in Coconut source)
from prelude.System.Envy import EnvVar  #11 (line in Coconut source)
from prelude.System.Envy import Option  #11 (line in Coconut source)
from prelude.System.Envy import decode  #11 (line in Coconut source)
from prelude.System.Envy import decodeEnv  #11 (line in Coconut source)
from prelude.System.Envy import decodeWithDefaults  #11 (line in Coconut source)
from prelude.System.Envy import env  #11 (line in Coconut source)
from prelude.System.Envy import envMaybe  #11 (line in Coconut source)
from prelude.System.Envy import envVar  #11 (line in Coconut source)
from prelude.System.Envy import fromVar  #11 (line in Coconut source)
from prelude.System.Envy import gFromEnvCustom  #11 (line in Coconut source)
from prelude.System.Envy import makeEnv  #11 (line in Coconut source)
from prelude.System.Envy import runEnv  #11 (line in Coconut source)
from prelude.System.Envy import setEnvironment  #11 (line in Coconut source)
from prelude.System.Envy import setEnvironment_  #11 (line in Coconut source)
from prelude.System.Envy import toEnv  #11 (line in Coconut source)
from prelude.System.Envy import toVar  #11 (line in Coconut source)
from prelude.System.Envy import unsetEnvironment  #11 (line in Coconut source)
from prelude.System.Envy import unsetEnvironment_  #11 (line in Coconut source)
from prelude.System.Envy import _coconut_op_U2e_U21_U3d  #11 (line in Coconut source)
import prelude.Data.Cache as Cache  #33 (line in Coconut source)
import prelude.Data.Cache.LRU as LRU  #34 (line in Coconut source)
import prelude.Data.Cache.LRU.IO as LRUIO  #35 (line in Coconut source)

from .helpers import raised  #37 (line in Coconut source)


# System.Envy:


class PGConfig(_coconut.NamedTuple("PGConfig", [("pgHost", 'str'), ("pg_port", 'int'), ("pgPassword", 'Maybe[str]'), ("pgLimit", 'Sum[int]'), ("pgTLS", 'bool')])):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('pgHost', 'pg_port', 'pgPassword', 'pgLimit', 'pgTLS')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        pgHost: str  #43 (line in Coconut source)
        pg_port: int  #43 (line in Coconut source)
        pgPassword: Maybe[str]  #43 (line in Coconut source)
        pgLimit: Sum[int]  #43 (line in Coconut source)
        pgTLS: bool  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pgHost, pg_port, pgPassword, pgLimit, pgTLS,) = _coconut.data_field_getters(5)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pgHost', 'pg_port', 'pgPassword', 'pgLimit', 'pgTLS'))  #43 (line in Coconut source)


class Custom(_coconut.NamedTuple("Custom", [("host", 'str'), ("port", 'int')])):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('host', 'port')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        host: str  #52 (line in Coconut source)
        port: int  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

    @staticmethod  #53 (line in Coconut source)
    @do  #54 (line in Coconut source)
    async def __fromEnv__(default: Maybe[Custom]) -> ExceptT[str, IO, Custom]:  #55 (line in Coconut source)
        host = await env("CUSTOM_HOST")  #56 (line in Coconut source)
        port = await ((_coconut_op_U2e_U21_U3d)(envMaybe("CUSTOM_PORT", int), 5432))  #57 (line in Coconut source)
        return pure(Custom(host, port))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __toEnv__(self) -> EnvList:  #60 (line in Coconut source)
        return _coconut_tail_call_of(makeEnv)(  #60 (line in Coconut source)
            [envVar("CUSTOM_HOST", self.host), envVar("CUSTOM_PORT", self.port)])  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #60 (line in Coconut source)

def test_envy(monkeypatch: pytest.MonkeyPatch) -> None:  #65 (line in Coconut source)
    consume(  #66 (line in Coconut source)
        (monkeypatch.delenv(name, raising=False)  #67 (line in Coconut source)
        for name in ("PG_HOST", "PG_PORT", "PG_PASSWORD", "PG_LIMIT", "PG_TL_S")))  #68 (line in Coconut source)
    default = PGConfig("localhost", 5432, nothing, Sum(3), True)  #70 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Left("Variable not found for: PG_HOST")  #71 (line in Coconut source)
    assert unIO(decode(PGConfig)) == nothing  #72 (line in Coconut source)
    assert unIO(decodeWithDefaults(default)) == default  #73 (line in Coconut source)
    monkeypatch.setenv("PG_HOST", "db")  #74 (line in Coconut source)
    monkeypatch.setenv("PG_PORT", "80")  #75 (line in Coconut source)
    monkeypatch.setenv("PG_PASSWORD", "x")  #76 (line in Coconut source)
    config = unIO(decodeWithDefaults(default))  #77 (line in Coconut source)
    assert config == PGConfig("db", 80, Just("x"), Sum(3), True)  #78 (line in Coconut source)
    # something optional doesn't have to be there, but it has to make sense if it is
    class Optional(_coconut.NamedTuple("Optional", [("pgPort", 'int'), ("envyNope", '_coconut.typing.Optional[int]'), ("envyMaybe", 'Maybe[int]')])):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
        _coconut_is_data = True  #80 (line in Coconut source)
        __match_args__ = ('pgPort', 'envyNope', 'envyMaybe')  #80 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
        def __eq__(self, other):  #80 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
        def __hash__(self):  #80 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
        if not TYPE_CHECKING:  #80 (line in Coconut source)
            pgPort: int  #80 (line in Coconut source)
            envyNope: _coconut.typing.Optional[int]  #80 (line in Coconut source)
            envyMaybe: Maybe[int]  #80 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #80 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (pgPort, envyNope, envyMaybe,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe}, data_fields=('pgPort', 'envyNope', 'envyMaybe'))  #80 (line in Coconut source)
    assert unIO(decodeEnv(Optional)) == Right(Optional(80, None, nothing))  #81 (line in Coconut source)
    monkeypatch.setenv("ENVY_MAYBE", "1")  #82 (line in Coconut source)
    assert unIO(decodeEnv(Optional)) == Right(Optional(80, None, Just(1)))  #83 (line in Coconut source)
    monkeypatch.setenv("ENVY_MAYBE", "one")  #84 (line in Coconut source)
    assert (isinstance)(unIO(decodeEnv(Optional)), Left)  #85 (line in Coconut source)
    monkeypatch.setenv("PG_PORT", "eighty")  #86 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Left(  #87 (line in Coconut source)
        'Parse failure: could not parse variable "PG_PORT" into type int')  #88 (line in Coconut source)
    names = [v.variableName for v in toEnv(config).variables]  #90 (line in Coconut source)
    assert names[:4] == ["PG_HOST", "PG_PORT", "PG_PASSWORD", "PG_LIMIT"]  #91 (line in Coconut source)
    # and back again
    assert unIO(setEnvironment_(config)) == Right(())  #93 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Right(config)  #94 (line in Coconut source)
    assert unIO(unsetEnvironment_(config)) == Right(())  #95 (line in Coconut source)
    assert unIO(decode(PGConfig)) == nothing  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envy)  #65 (line in Coconut source)


def test_envy_custom(monkeypatch: pytest.MonkeyPatch) -> None:  #99 (line in Coconut source)
    monkeypatch.setenv("CUSTOM_HOST", "h")  #100 (line in Coconut source)
    monkeypatch.delenv("CUSTOM_PORT", raising=False)  #101 (line in Coconut source)
    assert unIO(decodeEnv(Custom)) == Right(Custom("h", 5432))  #102 (line in Coconut source)
    assert toEnv(Custom("a", 1)) == EnvList(  #103 (line in Coconut source)
        [EnvVar("CUSTOM_HOST", "a"), EnvVar("CUSTOM_PORT", "1")])  #104 (line in Coconut source)
    monkeypatch.setenv("APP_NAME", "n")  #106 (line in Coconut source)
    class Settings(_coconut.NamedTuple("Settings", [("settingsName", 'str')])):  #107 (line in Coconut source)
        __slots__ = ()  #107 (line in Coconut source)
        _coconut_is_data = True  #107 (line in Coconut source)
        __match_args__ = ('settingsName',)  #107 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
        def __eq__(self, other):  #107 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
        def __hash__(self):  #107 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
        if not TYPE_CHECKING:  #107 (line in Coconut source)
            settingsName: str  #107 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (settingsName,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('settingsName',))  #107 (line in Coconut source)
    assert unIO(runEnv(gFromEnvCustom(Option(8, "app"), Settings))) == Right(  #108 (line in Coconut source)
        Settings("n"))  #109 (line in Coconut source)
    variables = makeEnv([envVar("PRELUDE_TEST_A", 1), envVar("PRELUDE_TEST_B", "x y")])  #111 (line in Coconut source)
    assert unIO(setEnvironment(variables)) == Right(())  #112 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        unIO(runEnv(env("PRELUDE_TEST_B"))) == Right("x y")  #114 (line in Coconut source)
        and unIO(runEnv(env("PRELUDE_TEST_A", int))) == Right(1))  #115 (line in Coconut source)
    assert unIO(unsetEnvironment(variables)) == Right(())  #117 (line in Coconut source)
    assert (isinstance)(unIO(setEnvironment(makeEnv([envVar("", 1),]))), Left)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envy_custom)  #99 (line in Coconut source)


def test_vars() -> None:  #121 (line in Coconut source)
    cases = [  #122 (line in Coconut source)
        ("a b", str),  #123 (line in Coconut source)
        (3, int),  #124 (line in Coconut source)
        (-1.5, float),  #125 (line in Coconut source)
        (True, bool),  #126 (line in Coconut source)
        (Just(3), Maybe[int]),  #127 (line in Coconut source)
        (nothing, Maybe[int]),  #128 (line in Coconut source)
        (Sum(2), Sum[int])]  #129 (line in Coconut source)
    assert [fromVar(tp, toVar(x)) for x, tp in cases] == [Just(x) for x, _ in cases]  #131 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #132 (line in Coconut source)
    assert (  #132 (line in Coconut source)
        fromVar(int, "x") == nothing  #133 (line in Coconut source)
        and fromVar(_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_0], "") == Just(None)  #134 (line in Coconut source)
        and fromVar(bytes, "a") == Just(b"a"))  #135 (line in Coconut source)


# Data.Cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vars)  #121 (line in Coconut source)


def test_cache() -> None:  #142 (line in Coconut source)
    cache = unIO(Cache.newCache(nothing))  #143 (line in Coconut source)
    unIO(Cache.insert(cache, "a", 1))  #144 (line in Coconut source)
    unIO(Cache.insert_(cache, Just(TimeSpec(100, 0)), "b", 2))  #145 (line in Coconut source)
    unIO(Cache.insert_(cache, Just(TimeSpec(-1, 0)), "c", 3))  #146 (line in Coconut source)
    assert unIO(Cache.size(cache)) == 3 and sorted(unIO(Cache.keys(cache))) == [  #147 (line in Coconut source)
        "a", "b", "c"]  #148 (line in Coconut source)
    assert [unIO(Cache.lookup_(cache, k)) for k in "abcd"] == [  #150 (line in Coconut source)
        Just(1), Just(2), nothing, nothing]  #151 (line in Coconut source)
    assert unIO(Cache.size(cache)) == 3  #153 (line in Coconut source)
    assert unIO(Cache.lookup(cache, "c")) == nothing and unIO(Cache.size(cache)) == 2  #154 (line in Coconut source)
    copied = unIO(Cache.copyCache(cache))  #155 (line in Coconut source)
    unIO(Cache.delete(cache, "a"))  #156 (line in Coconut source)
    assert (  #157 (line in Coconut source)
        unIO(Cache.lookup(cache, "a")) == nothing  #158 (line in Coconut source)
        and unIO(Cache.lookup(copied, "a")) == Just(1))  #159 (line in Coconut source)
    unIO(Cache.filterWithKey(lambda k, x: x == 1, copied))  #161 (line in Coconut source)
    assert unIO(Cache.toList(copied)) == [("a", 1, nothing),]  #162 (line in Coconut source)
    unIO(Cache.purge(copied))  #163 (line in Coconut source)
    assert unIO(Cache.size(copied)) == 0  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache)  #142 (line in Coconut source)


def test_cache_expiration() -> None:  #167 (line in Coconut source)
    cache = unIO(Cache.newCache(Just(TimeSpec(-1, 0))))  #168 (line in Coconut source)
    unIO(Cache.insert(cache, "old", 1))  #169 (line in Coconut source)
    lasting = Cache.setDefaultExpiration(cache, Just(TimeSpec(100, 0)))  #170 (line in Coconut source)
    before = unIO(getTime(Monotonic()))  #171 (line in Coconut source)
    unIO(Cache.insert(lasting, "new", 2))  #172 (line in Coconut source)
    assert (  #173 (line in Coconut source)
        Cache.defaultExpiration(cache) == Just(TimeSpec(-1, 0))  #174 (line in Coconut source)
        and unIO(Cache.size(cache)) == 2)  #175 (line in Coconut source)
    unIO(Cache.purgeExpired(cache))  #177 (line in Coconut source)
    [(k, x, expiration)] = unIO(Cache.toList(cache))  #178 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        (k, x) == ("new", 2)  #180 (line in Coconut source)
        and (isinstance)(expiration, Just)  #181 (line in Coconut source)
        and expiration.x >= before + TimeSpec(100, 0))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache_expiration)  #167 (line in Coconut source)


def test_fetch_with_cache() -> None:  #186 (line in Coconut source)
    cache = unIO(Cache.newCache(nothing))  #187 (line in Coconut source)
    fetched: T.List[int] = []  #188 (line in Coconut source)
    @_coconut_tco  # type: ignore  #189 (line in Coconut source)
    def _coconut_lambda_0(n: int):  # type: ignore  #189 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: fetched.append(n) or n * n)  # type: ignore  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  # type: ignore  #189 (line in Coconut source)



    square = _coconut_lambda_0  # type: ignore  #189 (line in Coconut source)
    assert [unIO(Cache.fetchWithCache(cache, n, square)) for n in (2, 3, 2, 3)] == [  #190 (line in Coconut source)
        4, 9, 4, 9]  #191 (line in Coconut source)
    assert fetched == [2, 3]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fetch_with_cache)  #186 (line in Coconut source)


def test_lru() -> None:  #196 (line in Coconut source)
    items: T.List[(_coconut.typing.Tuple[str, int])] = [("a", 1), ("b", 2), ("c", 3)]  #197 (line in Coconut source)
    lru = LRU.fromList(3, items)  #198 (line in Coconut source)
    assert LRU.toList(lru) == [("a", 1), ("b", 2), ("c", 3)] and LRU.maxSize(lru) == 3  #199 (line in Coconut source)
    used, found = LRU.lookup("c", lru)  #200 (line in Coconut source)
    assert found == Just(3) and [k for k, _ in LRU.toList(used)] == ["c", "a", "b"]  #201 (line in Coconut source)
    assert LRU.lookup("z", lru) == (lru, nothing)  #202 (line in Coconut source)
    full, dropped = LRU.insertInforming("d", 4, used)  #203 (line in Coconut source)
    assert dropped == Just(("b", 2)) and LRU.toList(full) == [  #204 (line in Coconut source)
        ("d", 4), ("c", 3), ("a", 1)]  #205 (line in Coconut source)
    assert LRU.toList(LRU.insert("a", 0, full)) == [("a", 0), ("d", 4), ("c", 3)]  #207 (line in Coconut source)
    deleted, gone = LRU.delete("c", full)  #208 (line in Coconut source)
    assert (  #209 (line in Coconut source)
        gone == Just(3)  #210 (line in Coconut source)
        and LRU.size(deleted) == 2  #211 (line in Coconut source)
        and LRU.delete("c", deleted)[1] == nothing)  #212 (line in Coconut source)
    rest, popped = LRU.pop(deleted)  #214 (line in Coconut source)
    assert popped == Just(("a", 1)) and LRU.toList(rest) == [("d", 4),]  #215 (line in Coconut source)
    assert LRU.pop(LRU.newLRU(1))[1] == nothing  #216 (line in Coconut source)
    assert LRU.size(reduce(lambda m, n: LRU.insert(n, n, m), range(50), LRU.newLRU())) == 50  #217 (line in Coconut source)
    assert (isinstance)(raised(lambda: LRU.newLRU(0)), ValueError)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lru)  #196 (line in Coconut source)


def test_lru_io() -> None:  #221 (line in Coconut source)
    cache = unIO(LRUIO.newAtomicLRU(2))  #222 (line in Coconut source)
    unIO(LRUIO.insert("a", 1, cache))  #223 (line in Coconut source)
    unIO(LRUIO.insert("b", 2, cache))  #224 (line in Coconut source)
    assert unIO(LRUIO.lookup("a", cache)) == Just(1)  #225 (line in Coconut source)
    unIO(LRUIO.insert("c", 3, cache))  #226 (line in Coconut source)
    assert (  #227 (line in Coconut source)
        unIO(LRUIO.toList(cache)) == [("c", 3), ("a", 1)]  #228 (line in Coconut source)
        and unIO(LRUIO.lookup("b", cache)) == nothing)  #229 (line in Coconut source)
    assert unIO(LRUIO.maxSize(cache)) == 2 and unIO(LRUIO.size(cache)) == 2  #231 (line in Coconut source)
    unIO(LRUIO.modifyAtomicLRU(_coconut_partial(LRU.insert, "d", 4), cache))  #232 (line in Coconut source)
    unIO(LRUIO.modifyAtomicLRU_(_coconut_base_compose(_coconut_partial(LRU.insert, "e", 5), (pure, 0, False)), cache))  #233 (line in Coconut source)
    assert unIO(LRUIO.delete("e", cache)) == Just(5) and unIO(LRUIO.pop(cache)) == Just(  #234 (line in Coconut source)
        ("d", 4))  #235 (line in Coconut source)
    assert unIO(LRUIO.pop(cache)) == nothing  #237 (line in Coconut source)
    assert unIO(LRUIO.toList(unIO(LRUIO.fromList(None, [(1, 2), (3, 4)])))) == [  #238 (line in Coconut source)
        (1, 2), (3, 4)]  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lru_io)  #221 (line in Coconut source)
