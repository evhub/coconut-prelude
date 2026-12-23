#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc61a06f4

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_envy_cache.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests of System.Envy and Data.Cache."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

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
from prelude.Data import Cache  #26 (line in Coconut source)
from prelude.Data.Cache import LRU  #27 (line in Coconut source)
import prelude.Data.Cache.LRU.IO as LRUIO  #28 (line in Coconut source)

from .helpers import raised  #30 (line in Coconut source)


# System.Envy:


class PGConfig(_coconut.typing.NamedTuple("PGConfig", [("pgHost", 'str'), ("pg_port", 'int'), ("pgPassword", 'Maybe[str]'), ("pgLimit", 'Sum[int]'), ("pgTLS", 'bool')])):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('pgHost', 'pg_port', 'pgPassword', 'pgLimit', 'pgTLS')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        pgHost: str  #36 (line in Coconut source)
        pg_port: int  #36 (line in Coconut source)
        pgPassword: Maybe[str]  #36 (line in Coconut source)
        pgLimit: Sum[int]  #36 (line in Coconut source)
        pgTLS: bool  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pgHost, pg_port, pgPassword, pgLimit, pgTLS,) = _coconut.data_field_getters(5)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pgHost', 'pg_port', 'pgPassword', 'pgLimit', 'pgTLS'))  #36 (line in Coconut source)


class Custom(_coconut.typing.NamedTuple("Custom", [("host", 'str'), ("port", 'int')])):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('host', 'port')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        host: str  #39 (line in Coconut source)
        port: int  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @staticmethod  #40 (line in Coconut source)
    @do  #41 (line in Coconut source)
    async def __fromEnv__(default: Maybe[Custom]) -> ExceptT[str, IO, Custom]:  #42 (line in Coconut source)
        host = await env("CUSTOM_HOST")  #43 (line in Coconut source)
        port = await ((_coconut_op_U2e_U21_U3d)(envMaybe("CUSTOM_PORT", int), 5432))  #44 (line in Coconut source)
        return pure(Custom(host, port))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __toEnv__(self) -> EnvList:  #47 (line in Coconut source)
        return _coconut_tail_call_of(makeEnv)([envVar("CUSTOM_HOST", self.host), envVar("CUSTOM_PORT", self.port)])  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #47 (line in Coconut source)

def test_envy(monkeypatch: pytest.MonkeyPatch) -> None:  #50 (line in Coconut source)
    consume(  #51 (line in Coconut source)
        (monkeypatch.delenv(name, raising=False)  #52 (line in Coconut source)
        for name in ("PG_HOST", "PG_PORT", "PG_PASSWORD", "PG_LIMIT", "PG_TL_S")))  #53 (line in Coconut source)
    default = PGConfig("localhost", 5432, nothing, Sum(3), True)  #55 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Left("Variable not found for: PG_HOST")  #56 (line in Coconut source)
    assert unIO(decode(PGConfig)) == nothing  #57 (line in Coconut source)
    assert unIO(decodeWithDefaults(default)) == default  #58 (line in Coconut source)
    monkeypatch.setenv("PG_HOST", "db")  #59 (line in Coconut source)
    monkeypatch.setenv("PG_PORT", "80")  #60 (line in Coconut source)
    monkeypatch.setenv("PG_PASSWORD", "x")  #61 (line in Coconut source)
    config = unIO(decodeWithDefaults(default))  #62 (line in Coconut source)
    assert config == PGConfig("db", 80, Just("x"), Sum(3), True)  #63 (line in Coconut source)
# something optional doesn't have to be there, but it has to make sense if it is
    class Optional(_coconut.typing.NamedTuple("Optional", [("pgPort", 'int'), ("envyNope", '_coconut.typing.Optional[int]'), ("envyMaybe", 'Maybe[int]')])):  #65 (line in Coconut source)
        __slots__ = ()  #65 (line in Coconut source)
        _coconut_is_data = True  #65 (line in Coconut source)
        __match_args__ = ('pgPort', 'envyNope', 'envyMaybe')  #65 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
        def __eq__(self, other):  #65 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
        def __hash__(self):  #65 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
        if not TYPE_CHECKING:  #65 (line in Coconut source)
            pgPort: int  #65 (line in Coconut source)
            envyNope: _coconut.typing.Optional[int]  #65 (line in Coconut source)
            envyMaybe: Maybe[int]  #65 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (pgPort, envyNope, envyMaybe,) = _coconut.data_field_getters(3)  #65 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"int": lambda: int, "_coconut": lambda: _coconut, "Maybe": lambda: Maybe}, data_fields=('pgPort', 'envyNope', 'envyMaybe'))  #65 (line in Coconut source)
    assert unIO(decodeEnv(Optional)) == Right(Optional(80, None, nothing))  #66 (line in Coconut source)
    monkeypatch.setenv("ENVY_MAYBE", "1")  #67 (line in Coconut source)
    assert unIO(decodeEnv(Optional)) == Right(Optional(80, None, Just(1)))  #68 (line in Coconut source)
    monkeypatch.setenv("ENVY_MAYBE", "one")  #69 (line in Coconut source)
    assert (isinstance)(unIO(decodeEnv(Optional)), Left)  #70 (line in Coconut source)
    monkeypatch.setenv("PG_PORT", "eighty")  #71 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Left('Parse failure: could not parse variable "PG_PORT" into type int')  #72 (line in Coconut source)
    names = [v.variableName for v in toEnv(config).variables]  #73 (line in Coconut source)
    assert names[:4] == ["PG_HOST", "PG_PORT", "PG_PASSWORD", "PG_LIMIT"]  #74 (line in Coconut source)
# and back again
    assert unIO(setEnvironment_(config)) == Right(())  #76 (line in Coconut source)
    assert unIO(decodeEnv(PGConfig)) == Right(config)  #77 (line in Coconut source)
    assert unIO(unsetEnvironment_(config)) == Right(())  #78 (line in Coconut source)
    assert unIO(decode(PGConfig)) == nothing  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envy)  #50 (line in Coconut source)


def test_envy_custom(monkeypatch: pytest.MonkeyPatch) -> None:  #82 (line in Coconut source)
    monkeypatch.setenv("CUSTOM_HOST", "h")  #83 (line in Coconut source)
    monkeypatch.delenv("CUSTOM_PORT", raising=False)  #84 (line in Coconut source)
    assert unIO(decodeEnv(Custom)) == Right(Custom("h", 5432))  #85 (line in Coconut source)
    assert toEnv(Custom("a", 1)) == EnvList([EnvVar("CUSTOM_HOST", "a"), EnvVar("CUSTOM_PORT", "1")])  #86 (line in Coconut source)
    monkeypatch.setenv("APP_NAME", "n")  #87 (line in Coconut source)
    class Settings(_coconut.typing.NamedTuple("Settings", [("settingsName", 'str')])):  #88 (line in Coconut source)
        __slots__ = ()  #88 (line in Coconut source)
        _coconut_is_data = True  #88 (line in Coconut source)
        __match_args__ = ('settingsName',)  #88 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
        def __eq__(self, other):  #88 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
        def __hash__(self):  #88 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
        if not TYPE_CHECKING:  #88 (line in Coconut source)
            settingsName: str  #88 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (settingsName,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('settingsName',))  #88 (line in Coconut source)
    assert unIO(runEnv(gFromEnvCustom(Option(8, "app"), Settings))) == Right(Settings("n"))  #89 (line in Coconut source)
    variables = makeEnv([envVar("PRELUDE_TEST_A", 1), envVar("PRELUDE_TEST_B", "x y")])  #90 (line in Coconut source)
    assert unIO(setEnvironment(variables)) == Right(())  #91 (line in Coconut source)
    assert unIO(runEnv(env("PRELUDE_TEST_B"))) == Right("x y") and unIO(runEnv(env("PRELUDE_TEST_A", int))) == Right(1)  #92 (line in Coconut source)
    assert unIO(unsetEnvironment(variables)) == Right(())  #93 (line in Coconut source)
    assert (isinstance)(unIO(setEnvironment(makeEnv([envVar("", 1),]))), Left)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_envy_custom)  #82 (line in Coconut source)


def test_vars() -> None:  #97 (line in Coconut source)
    cases = [("a b", str), (3, int), (-1.5, float), (True, bool), (Just(3), Maybe[int]), (nothing, Maybe[int]), (Sum(2), Sum[int])]  #98 (line in Coconut source)
    assert [fromVar(tp, toVar(x)) for x, tp in cases] == [Just(x) for x, _ in cases]  #99 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #100 (line in Coconut source)
    assert fromVar(int, "x") == nothing and fromVar(_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_0], "") == Just(None) and fromVar(bytes, "a") == Just(b"a")  #100 (line in Coconut source)


# Data.Cache:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vars)  #97 (line in Coconut source)


def test_cache() -> None:  #106 (line in Coconut source)
    cache = unIO(Cache.newCache(nothing))  #107 (line in Coconut source)
    unIO(Cache.insert(cache, "a", 1))  #108 (line in Coconut source)
    unIO(Cache.insert_(cache, Just(TimeSpec(100, 0)), "b", 2))  #109 (line in Coconut source)
    unIO(Cache.insert_(cache, Just(TimeSpec(-1, 0)), "c", 3))  #110 (line in Coconut source)
    assert unIO(Cache.size(cache)) == 3 and sorted(unIO(Cache.keys(cache))) == ["a", "b", "c"]  #111 (line in Coconut source)
    assert [unIO(Cache.lookup_(cache, k)) for k in "abcd"] == [Just(1), Just(2), nothing, nothing]  #112 (line in Coconut source)
    assert unIO(Cache.size(cache)) == 3  #113 (line in Coconut source)
    assert unIO(Cache.lookup(cache, "c")) == nothing and unIO(Cache.size(cache)) == 2  #114 (line in Coconut source)
    copied = unIO(Cache.copyCache(cache))  #115 (line in Coconut source)
    unIO(Cache.delete(cache, "a"))  #116 (line in Coconut source)
    assert unIO(Cache.lookup(cache, "a")) == nothing and unIO(Cache.lookup(copied, "a")) == Just(1)  #117 (line in Coconut source)
    unIO(Cache.filterWithKey(lambda k, x: x == 1, copied))  #118 (line in Coconut source)
    assert unIO(Cache.toList(copied)) == [("a", 1, nothing),]  #119 (line in Coconut source)
    unIO(Cache.purge(copied))  #120 (line in Coconut source)
    assert unIO(Cache.size(copied)) == 0  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache)  #106 (line in Coconut source)


def test_cache_expiration() -> None:  #124 (line in Coconut source)
    cache = unIO(Cache.newCache(Just(TimeSpec(-1, 0))))  #125 (line in Coconut source)
    unIO(Cache.insert(cache, "old", 1))  #126 (line in Coconut source)
    lasting = Cache.setDefaultExpiration(cache, Just(TimeSpec(100, 0)))  #127 (line in Coconut source)
    before = unIO(getTime(Monotonic()))  #128 (line in Coconut source)
    unIO(Cache.insert(lasting, "new", 2))  #129 (line in Coconut source)
    assert Cache.defaultExpiration(cache) == Just(TimeSpec(-1, 0)) and unIO(Cache.size(cache)) == 2  #130 (line in Coconut source)
    unIO(Cache.purgeExpired(cache))  #131 (line in Coconut source)
    [(k, x, expiration)] = unIO(Cache.toList(cache))  #132 (line in Coconut source)
    assert (k, x) == ("new", 2) and (isinstance)(expiration, Just) and expiration.x >= before + TimeSpec(100, 0)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache_expiration)  #124 (line in Coconut source)


def test_fetch_with_cache() -> None:  #136 (line in Coconut source)
    cache = unIO(Cache.newCache(nothing))  #137 (line in Coconut source)
    fetched: T.List[int] = []  #138 (line in Coconut source)
    @_coconut_tco  # type: ignore  #139 (line in Coconut source)
    def _coconut_lambda_0(n: int):  # type: ignore  #139 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: fetched.append(n) or n * n)  # type: ignore  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"int": lambda: int})  # type: ignore  #139 (line in Coconut source)



    square = _coconut_lambda_0  # type: ignore  #139 (line in Coconut source)
    assert [unIO(Cache.fetchWithCache(cache, n, square)) for n in (2, 3, 2, 3)] == [4, 9, 4, 9]  #140 (line in Coconut source)
    assert fetched == [2, 3]  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fetch_with_cache)  #136 (line in Coconut source)


def test_lru() -> None:  #144 (line in Coconut source)
    items: T.List[(_coconut.typing.Tuple[str, int])] = [("a", 1), ("b", 2), ("c", 3)]  #145 (line in Coconut source)
    lru = LRU.fromList(3, items)  #146 (line in Coconut source)
    assert LRU.toList(lru) == [("a", 1), ("b", 2), ("c", 3)] and LRU.maxSize(lru) == 3  #147 (line in Coconut source)
    used, found = LRU.lookup("c", lru)  #148 (line in Coconut source)
    assert found == Just(3) and [k for k, _ in LRU.toList(used)] == ["c", "a", "b"]  #149 (line in Coconut source)
    assert LRU.lookup("z", lru) == (lru, nothing)  #150 (line in Coconut source)
    full, dropped = LRU.insertInforming("d", 4, used)  #151 (line in Coconut source)
    assert dropped == Just(("b", 2)) and LRU.toList(full) == [("d", 4), ("c", 3), ("a", 1)]  #152 (line in Coconut source)
    assert LRU.toList(LRU.insert("a", 0, full)) == [("a", 0), ("d", 4), ("c", 3)]  #153 (line in Coconut source)
    deleted, gone = LRU.delete("c", full)  #154 (line in Coconut source)
    assert gone == Just(3) and LRU.size(deleted) == 2 and LRU.delete("c", deleted)[1] == nothing  #155 (line in Coconut source)
    rest, popped = LRU.pop(deleted)  #156 (line in Coconut source)
    assert popped == Just(("a", 1)) and LRU.toList(rest) == [("d", 4),]  #157 (line in Coconut source)
    assert LRU.pop(LRU.newLRU(1))[1] == nothing  #158 (line in Coconut source)
    assert LRU.size(reduce(lambda m, n: LRU.insert(n, n, m), range(50), LRU.newLRU())) == 50  #159 (line in Coconut source)
    assert (isinstance)(raised(lambda: LRU.newLRU(0)), ValueError)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lru)  #144 (line in Coconut source)


def test_lru_io() -> None:  #163 (line in Coconut source)
    cache = unIO(LRUIO.newAtomicLRU(2))  #164 (line in Coconut source)
    unIO(LRUIO.insert("a", 1, cache))  #165 (line in Coconut source)
    unIO(LRUIO.insert("b", 2, cache))  #166 (line in Coconut source)
    assert unIO(LRUIO.lookup("a", cache)) == Just(1)  #167 (line in Coconut source)
    unIO(LRUIO.insert("c", 3, cache))  #168 (line in Coconut source)
    assert unIO(LRUIO.toList(cache)) == [("c", 3), ("a", 1)] and unIO(LRUIO.lookup("b", cache)) == nothing  #169 (line in Coconut source)
    assert unIO(LRUIO.maxSize(cache)) == 2 and unIO(LRUIO.size(cache)) == 2  #170 (line in Coconut source)
    unIO(LRUIO.modifyAtomicLRU(_coconut_partial(LRU.insert, "d", 4), cache))  #171 (line in Coconut source)
    unIO(LRUIO.modifyAtomicLRU_(_coconut_base_compose(_coconut_partial(LRU.insert, "e", 5), (pure, 0, False)), cache))  #172 (line in Coconut source)
    assert unIO(LRUIO.delete("e", cache)) == Just(5) and unIO(LRUIO.pop(cache)) == Just(("d", 4))  #173 (line in Coconut source)
    assert unIO(LRUIO.pop(cache)) == nothing  #174 (line in Coconut source)
    assert unIO(LRUIO.toList(unIO(LRUIO.fromList(None, [(1, 2), (3, 4)])))) == [(1, 2), (3, 4)]  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lru_io)  #163 (line in Coconut source)
