#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2d687aa

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/System/Envy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Envy (the envy package): settings from environment variables, by the
fields of a data type.

    from prelude.System.Envy import decodeEnv, decodeWithDefaults

    data PGConfig(pgHost: str, pgPort: int, pgPassword: Maybe[str])

    decodeEnv(PGConfig)      # Right(PGConfig("localhost", 5432, nothing)), from PG_HOST, PG_PORT, ...
    decodeWithDefaults(PGConfig("localhost", 5432, nothing))

A field's variable is its name in capitals, with an underscore between words. A
field whose type is a Maybe (or a str?) doesn't have to have one.
To read them another way, define __fromEnv__, a static method that's given the
defaults (Nothing if there aren't any), and gives an ExceptT over IO:

    @staticmethod
    @do
    async def __fromEnv__(default: Maybe[PGConfig]) -> ExceptT[str, IO, PGConfig]:
        host = await env("PG_HOST")
        port = await (envMaybe("PG_PORT", int) .!= 5432)
        return pure(PGConfig(host, port, nothing))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



import re as _re  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import bind  #28 (line in Coconut source)
from prelude.base.classes import noInstance  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.foldable import mapM_  #29 (line in Coconut source)
from prelude.base.foldable import traverse  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.io import IO  #31 (line in Coconut source)
from prelude.base.newtype import Wrapper  #32 (line in Coconut source)
from prelude.base.show import show  #33 (line in Coconut source)
from prelude.base.types import Either  #34 (line in Coconut source)
from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import Left  #34 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import Nothing  #34 (line in Coconut source)
from prelude.base.types import Right  #34 (line in Coconut source)
from prelude.base.types import Unit  #34 (line in Coconut source)
from prelude.base.types import either  #34 (line in Coconut source)
from prelude.base.types import maybe  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #35 (line in Coconut source)
from prelude.Control.Exception import try_  #35 (line in Coconut source)
from prelude.Control.Monad.Except import ExceptT  #36 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #36 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #37 (line in Coconut source)
from prelude.System.Environment import lookupEnv  #37 (line in Coconut source)
from prelude.System.Environment import setEnv  #37 (line in Coconut source)
from prelude.System.Environment import unsetEnv  #37 (line in Coconut source)
from prelude.Text.Read import readMaybe  #38 (line in Coconut source)
from prelude.typevars import TypeForm  #39 (line in Coconut source)
from prelude.util import field_types  #40 (line in Coconut source)
from prelude.util import type_parts  #40 (line in Coconut source)


class EnvVar(_coconut.typing.NamedTuple("EnvVar", [("variableName", 'str'), ("variableValue", 'str')])):  #43 (line in Coconut source)
    """
    data EnvVar = EnvVar {variableName :: String, variableValue :: String}
    -- a variable to set, usually made with envVar
    """  #47 (line in Coconut source)


    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('variableName', 'variableValue')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        variableName: str  #43 (line in Coconut source)
        variableValue: str  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variableName, variableValue,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variableName', 'variableValue'))  #43 (line in Coconut source)

class EnvList(_coconut.typing.NamedTuple("EnvList", [("variables", 'T.List[EnvVar]')])):  #50 (line in Coconut source)
    """
    newtype EnvList a = EnvList [EnvVar]
    """  #53 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('variables',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        variables: T.List[EnvVar]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (variables,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('variables',))  #50 (line in Coconut source)

def makeEnv(variables: _coconut.typing.Iterable[EnvVar]) -> EnvList:  #56 (line in Coconut source)
    """
    makeEnv :: [EnvVar] -> EnvList a
    """  #59 (line in Coconut source)
    return EnvList(list(variables))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeEnv)  #56 (line in Coconut source)


class Option(_coconut.typing.NamedTuple("Option", [("dropPrefixCount", 'int'), ("customPrefix", 'str')])):  #63 (line in Coconut source)
    """
    data Option = Option {dropPrefixCount :: Int, customPrefix :: String}
    -- how to make a field's name into a variable's: how much of its start to
    --  leave out first, and what to put before it, with an underscore
    """  #68 (line in Coconut source)


#: defOption :: Option
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('dropPrefixCount', 'customPrefix')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        dropPrefixCount: int  #63 (line in Coconut source)
        customPrefix: str  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dropPrefixCount, customPrefix,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    def __new__(cls, dropPrefixCount: int=0, customPrefix: str=""):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (dropPrefixCount, customPrefix))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #63 (line in Coconut source)
        _field_defaults = {"dropPrefixCount": __new__.__defaults__[0], "customPrefix": __new__.__defaults__[1]}  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dropPrefixCount', 'customPrefix'))  #63 (line in Coconut source)

defOption = Option()  #72 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def toVar(x: T.Any) -> str:  #78 (line in Coconut source)
        """
    toVar :: Var a => a -> String
    -- overridden by the __toVar__ method; the inverse of fromVar
    """  #78 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #82 (line in Coconut source)
    def toVar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    toVar :: Var a => a -> String
    -- overridden by the __toVar__ method; the inverse of fromVar
    """  #78 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #78 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #78 (line in Coconut source)
        while True:  #78 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #84 (line in Coconut source)
                if TYPE_CHECKING:  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #84 (line in Coconut source)
                    x = _coconut_sentinel  #84 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    x = _coconut_match_set_name_x  #84 (line in Coconut source)
                    if (defines)(x, "__toVar__"):  #84 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toVar__"))()  #84 (line in Coconut source)
                    else:  #84 (line in Coconut source)
                        _coconut_match_check_0 = False  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if TYPE_CHECKING:  #85 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                    x = _coconut_sentinel  #85 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, str):  #85 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  #85 (line in Coconut source)

                    return str(x)  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #86 (line in Coconut source)
                    x = _coconut_sentinel  #86 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bytes):  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)()  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if TYPE_CHECKING:  #87 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #87 (line in Coconut source)
                    x = _coconut_sentinel  #87 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #87 (line in Coconut source)
                    if not _coconut_match_kwargs:  #87 (line in Coconut source)
                        _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)
                    if x is None or (isinstance)(x, Nothing):  #87 (line in Coconut source)

                        return ""  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        _coconut_match_check_0 = False  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
                if TYPE_CHECKING:  #88 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #88 (line in Coconut source)
                    x = _coconut_sentinel  #88 (line in Coconut source)
                if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just):  #88 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)

                    try:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = toVar is _coconut_recursive_func_0  #88 (line in Coconut source)
                    except _coconut.NameError:  #88 (line in Coconut source)
                        _coconut_tre_check_0 = False  #88 (line in Coconut source)
                    if _coconut_tre_check_0:  #88 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #88 (line in Coconut source)
                        continue  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        return _coconut_tail_call_of(toVar)(x)  #88 (line in Coconut source)


            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
                if TYPE_CHECKING:  #89 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
                    x = _coconut_sentinel  #89 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Wrapper):  #89 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    x = _coconut_match_set_name_x  #89 (line in Coconut source)

                    try:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = toVar is _coconut_recursive_func_0  #89 (line in Coconut source)
                    except _coconut.NameError:  #89 (line in Coconut source)
                        _coconut_tre_check_0 = False  #89 (line in Coconut source)
                    if _coconut_tre_check_0:  #89 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #89 (line in Coconut source)
                        continue  #89 (line in Coconut source)
                    else:  #89 (line in Coconut source)
                        return _coconut_tail_call_of(toVar)(x.unwrap())  #89 (line in Coconut source)


            if not _coconut_match_check_0:  #90 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
                if TYPE_CHECKING:  #90 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
                    x = _coconut_sentinel  #90 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)

                    return _coconut_tail_call_of(show)(x)  #90 (line in Coconut source)



            if _coconut_match_check_0 is False:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toVar:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            return None  #78 (line in Coconut source)

    _coconut_recursive_func_0 = toVar  #78 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def fromVar(tp: TypeForm[_coconut_typevar_A_0], s: str) -> Maybe[_coconut_typevar_A_0]:  #93 (line in Coconut source)
    """
    fromVar :: Var a => String -> Maybe a
    -- given the type. A str is the whole variable, and anything else is as
    --  read reads it (a bool is True or False). Overridden by __fromVar__, a
    --  static method.
    """  #99 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #101 (line in Coconut source)


    return _coconut_tail_call_of(_from_var)(_coconut_where_origin_0, _coconut_where_args_0, s)  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVar)  #93 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _from_var(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Maybe[T.Any]:  #104 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Maybe[T.Any]'})  #105 (line in Coconut source)
    def _from_var(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #104 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #106 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #106 (line in Coconut source)
                origin = _coconut_sentinel  #106 (line in Coconut source)
                s = _coconut_sentinel  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #106 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #106 (line in Coconut source)
                s = _coconut_match_set_name_s  #106 (line in Coconut source)
                if (defines)(origin, "__fromVar__"):  #106 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromVar__"))(s)  #106 (line in Coconut source)
                else:  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #107 (line in Coconut source)
                origin = _coconut_sentinel  #107 (line in Coconut source)
                s = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #107 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_9  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #107 (line in Coconut source)
                s = _coconut_match_set_name_s  #107 (line in Coconut source)
                if origin in (str, T.Any, object):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(s)  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_1 = False  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #108 (line in Coconut source)
                s = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #108 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #108 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_10  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                s = _coconut_match_set_name_s  #108 (line in Coconut source)

                return _coconut_tail_call_of(Just)(s.encode())  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
            if _coconut_match_args_len == 3:  #109 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #109 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0):  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _from_var:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                return _coconut_tail_call_of(Just)(())  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #110 (line in Coconut source)
                origin = _coconut_sentinel  #110 (line in Coconut source)
                args = _coconut_sentinel  #110 (line in Coconut source)
                s = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #110 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #110 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #110 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #110 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_14  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #110 (line in Coconut source)
                args = _coconut_match_set_name_args  #110 (line in Coconut source)
                s = _coconut_match_set_name_s  #110 (line in Coconut source)
                if origin in (Maybe, Just):  #110 (line in Coconut source)

                    if s == "":  #111 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(nothing)  #111 (line in Coconut source)
                    return _coconut_tail_call_of(fmap)(Just, fromVar(args[0] if args else T.Any, s))  #111 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_1 = False  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #112 (line in Coconut source)
                args = _coconut_sentinel  #112 (line in Coconut source)
                s = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #112 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #112 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #112 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_15  #112 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_16  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                args = _coconut_match_set_name_args  #112 (line in Coconut source)
                s = _coconut_match_set_name_s  #112 (line in Coconut source)
                if type(None) in args:  #112 (line in Coconut source)

                    if s == "":  #113 (line in Coconut source)
                        return _coconut_tail_call_of(Just)(None)  #113 (line in Coconut source)
                    return _coconut_tail_call_of(fromVar)(T.Union[tuple((arg for arg in args if arg is not type(None)))], s)  #113 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_1 = False  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #114 (line in Coconut source)
                origin = _coconut_sentinel  #114 (line in Coconut source)
                args = _coconut_sentinel  #114 (line in Coconut source)
                s = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #114 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #114 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #114 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #114 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #114 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #114 (line in Coconut source)
                args = _coconut_match_set_name_args  #114 (line in Coconut source)
                s = _coconut_match_set_name_s  #114 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, Wrapper):  #114 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(origin, fromVar(next(iter(field_types(origin, args).values()), T.Any), s))  #115 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_1 = False  #114 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #116 (line in Coconut source)
                origin = _coconut_sentinel  #116 (line in Coconut source)
                s = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #116 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #116 (line in Coconut source)
                s = _coconut_match_set_name_s  #116 (line in Coconut source)

                return _coconut_tail_call_of(readMaybe)(s, origin)  #116 (line in Coconut source)


# Reading them:



        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_var:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




if not TYPE_CHECKING:  #129 (line in Coconut source)
    def _coconut_match_default_0():  #129 (line in Coconut source)
        return str  #129 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #122 (line in Coconut source)
    @_coconut.typing.overload  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def env(name: str) -> ExceptT[str, IO, str]:  #122 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
    @_coconut.typing.overload  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def env(name: str, tp: TypeForm[_coconut_typevar_A_1]) -> ExceptT[str, IO, _coconut_typevar_A_1]:  #122 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def env(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #122 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #126 (line in Coconut source)
    def env(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """
    env :: Var a => String -> Parser a
    -- the variable with this name, as a str unless a type is given
    """  #122 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        if not _coconut_match_check_2:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #129 (line in Coconut source)
                name = _coconut_sentinel  #129 (line in Coconut source)
                tp = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #129 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_21  #129 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_sentinel:  #129 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_default_0()  #129 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_22  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                name = _coconut_match_set_name_name  #129 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #129 (line in Coconut source)

                return _coconut_tail_call_of(ExceptT)((fmap)(_coconut_partial(maybe, Left(f"Variable not found for: {name}"), _coconut_partial(_parsed, name, tp)), lookupEnv(name)))  #130 (line in Coconut source)



        if _coconut_match_check_2 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def env[A]:', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def _parsed(name: str, tp: T.Any, s: str) -> Either[str, T.Any]:  #133 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #134 (line in Coconut source)
        Left(f"Parse failure: could not parse variable {show(name)} into type {_type_name(tp)}"), Right, fromVar(tp, s))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #133 (line in Coconut source)


def _type_name(tp: T.Any) -> str:  #139 (line in Coconut source)
    return tp.__name__ if (isinstance)(tp, type) else str(tp)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #139 (line in Coconut source)


if not TYPE_CHECKING:  #149 (line in Coconut source)
    def _coconut_match_default_1():  #149 (line in Coconut source)
        return str  #149 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #142 (line in Coconut source)
    @_coconut.typing.overload  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def envMaybe(name: str) -> ExceptT[str, IO, Maybe[str]]:  #142 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #142 (line in Coconut source)
    @_coconut.typing.overload  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def envMaybe(name: str, tp: TypeForm[_coconut_typevar_A_2]) -> ExceptT[str, IO, Maybe[_coconut_typevar_A_2]]:  #142 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def envMaybe(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params('0 name, tp=...')  #146 (line in Coconut source)
    def envMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    envMaybe :: Var a => String -> Parser (Maybe a)
    -- Nothing if it isn't there, or isn't one of its type
    """  #142 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        if not _coconut_match_check_3:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #149 (line in Coconut source)
                name = _coconut_sentinel  #149 (line in Coconut source)
                tp = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "tp" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #149 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp") if "tp" in _coconut_match_kwargs else _coconut_sentinel  #149 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_23  #149 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_sentinel:  #149 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_default_1()  #149 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_24  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_3 = True  #149 (line in Coconut source)
            if _coconut_match_check_3:  #149 (line in Coconut source)
                name = _coconut_match_set_name_name  #149 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #149 (line in Coconut source)

                return _coconut_tail_call_of(ExceptT)((fmap)(lambda found: Right((bind)(found, _coconut_partial(fromVar, tp))), lookupEnv(name)))  #149 (line in Coconut source)





        if _coconut_match_check_3 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def envMaybe[A]:', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




@_coconut_tco  #155 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: ExceptT[str, IO, Maybe[T.Any]], default: T.Any) -> ExceptT[str, IO, T.Any]:  #155 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(parser.__fmap__)(_coconut_partial(maybe, default, ident))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #155 (line in Coconut source)


def envVar(name: str, x: T.Any) -> EnvVar:  #162 (line in Coconut source)
    """
    (.=) :: Var a => String -> a -> EnvVar
    -- (.= is one of Coconut's own operators)
    """  #166 (line in Coconut source)
    return EnvVar(name, toVar(x))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(envVar)  #162 (line in Coconut source)


def _variable(option: Option, field: str) -> str:  #170 (line in Coconut source)
    """The name of the variable for a field."""  #171 (line in Coconut source)
    name = field[option.dropPrefixCount:]  #172 (line in Coconut source)
    words = name[:1].lower() + name[1:]  #173 (line in Coconut source)
# as in envy, the letter after a capital is part of its word, whatever it is
    snake = _re.sub("[A-Z].?", lambda m: "_" + m[0], words).upper()  #175 (line in Coconut source)
    return f"{option.customPrefix.upper()}_{snake}" if option.customPrefix else snake  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #170 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def gFromEnvCustom(option: Option, tp: T.Type[_coconut_typevar_A_3], default: Maybe[_coconut_typevar_A_3]=nothing) -> ExceptT[str, IO, _coconut_typevar_A_3]:  #179 (line in Coconut source)
    """
    gFromEnvCustom :: (Generic a, GFromEnv (Rep a)) => Option -> Maybe a -> Parser a
    -- a data type from the variables for its fields, or the default's ones
    """  #183 (line in Coconut source)
    origin, args = type_parts(tp)  #184 (line in Coconut source)
    if not (hasattr)(origin, "_fields"):  #185 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("FromEnv", origin)  #186 (line in Coconut source)
    fields = (  #187 (line in Coconut source)
        (list)(  #190 (line in Coconut source)
        (field_types(origin, args))  #188 (line in Coconut source)
        .items()))  #189 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda xs: origin(*xs), traverse(_coconut_partial(_field, option, default), fields))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gFromEnvCustom)  #179 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def _field(option: Option, default: Maybe[T.Any], field: (_coconut.typing.Tuple[str, T.Any])) -> ExceptT[str, IO, T.Any]:  #195 (line in Coconut source)
        """The parser of a field, given its name and type."""  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(option: Option, default: Maybe[T.Any], field: (_coconut.typing.Tuple[str, T.Any])) -> None:  #195 (line in Coconut source)
        if _coconut.isinstance(default, _coconut.unhandled_data_type(Just, 1)[0] or Just) and _coconut.isinstance(default, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #195 (line in Coconut source)
            pass  #195 (line in Coconut source)
        elif _coconut.isinstance(default, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #195 (line in Coconut source)
            _coconut.match_unhandled(default)  #195 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #195 (line in Coconut source)
        elif _coconut.isinstance(default, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #195 (line in Coconut source)
            _coconut.match_unhandled(default)  #195 (line in Coconut source)
            if _coconut.isinstance(field, _coconut.tuple) and _coconut.len(field) == 2:  #195 (line in Coconut source)
                pass  #195 (line in Coconut source)
            else:  #195 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(field, field if not _coconut.isinstance(field, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #195 (line in Coconut source)
        else:  #195 (line in Coconut source)
            _coconut.match_must_be_total(default)  #195 (line in Coconut source)

else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_match_params('3 option, default, field', {"option": 'Option', "default": 'Maybe[T.Any]', "field": '(_coconut.typing.Tuple[str, T.Any])', "return": 'ExceptT[str, IO, T.Any]'})  #196 (line in Coconut source)
    def _field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """The parser of a field, given its name and type."""  #195 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_4:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #198 (line in Coconut source)
                option = _coconut_sentinel  #198 (line in Coconut source)
                x = _coconut_sentinel  #198 (line in Coconut source)
                name = _coconut_sentinel  #198 (line in Coconut source)
                tp = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("option" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #198 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2]  #198 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_25, Just)) and ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #198 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Just, 'Just', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_26[0]  #198 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_26[1]  #198 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_4 = True  #198 (line in Coconut source)
            if _coconut_match_check_4:  #198 (line in Coconut source)
                option = _coconut_match_set_name_option  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                name = _coconut_match_set_name_name  #198 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #198 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _field:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                return _coconut_tail_call_of((_coconut_op_U2e_U21_U3d))(envMaybe(_variable(option, name), tp), getattr(x, name))  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #199 (line in Coconut source)
                option = _coconut_sentinel  #199 (line in Coconut source)
                name = _coconut_sentinel  #199 (line in Coconut source)
                tp = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("option" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #199 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #199 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, Nothing)) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 2):  #199 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_29[0]  #199 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_29[1]  #199 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_4 = True  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                option = _coconut_match_set_name_option  #199 (line in Coconut source)
                name = _coconut_match_set_name_name  #199 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #199 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #199 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _field:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)

                _coconut_where_variable_0 = _variable(option, name)  #202 (line in Coconut source)
                _coconut_where_absent_0 = fromVar(tp, "") if _is_optional(*type_parts(tp)) else nothing  #203 (line in Coconut source)


                if (isinstance)(_coconut_where_absent_0, Nothing):  #199 (line in Coconut source)
                    return _coconut_tail_call_of(env)(_coconut_where_variable_0, tp)  #199 (line in Coconut source)
                return _coconut_tail_call_of(ExceptT)(  #199 (line in Coconut source)
                    (fmap)(_coconut_partial(maybe, Right(_coconut_where_absent_0.x), _coconut_partial(_parsed, _coconut_where_variable_0, tp)), lookupEnv(_coconut_where_variable_0)))  #200 (line in Coconut source)


        if _coconut_match_check_4 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _field:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




def _is_optional(origin: T.Any, args: T.Tuple[T.Any, ...]) -> bool:  #206 (line in Coconut source)
    return origin in (Maybe, Just) or origin is T.Union and type(None) in args  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #206 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def fromEnv(tp: T.Type[_coconut_typevar_A_4], default: Maybe[_coconut_typevar_A_4]=nothing) -> ExceptT[str, IO, _coconut_typevar_A_4]:  #210 (line in Coconut source)
    """
    fromEnv :: FromEnv a => Maybe a -> Parser a
    -- overridden by __fromEnv__, a static method that's given the default
    """  #214 (line in Coconut source)
    if (defines)(tp, "__fromEnv__"):  #216 (line in Coconut source)
        return _coconut_tail_call_of(method(tp, "__fromEnv__"))(default)  #216 (line in Coconut source)
    return _coconut_tail_call_of(gFromEnvCustom)(defOption, tp, default)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEnv)  #210 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def runEnv(parser: ExceptT[str, IO, _coconut_typevar_A_5]) -> IO[Either[str, _coconut_typevar_A_5]]:  #221 (line in Coconut source)
    """
    runEnv :: Parser a -> IO (Either String a)
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(parser)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEnv)  #221 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def decodeEnv(tp: T.Type[_coconut_typevar_A_6]) -> IO[Either[str, _coconut_typevar_A_6]]:  #228 (line in Coconut source)
    """
    decodeEnv :: FromEnv a => IO (Either String a)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(runEnv)(fromEnv(tp))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeEnv)  #228 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def decode(tp: T.Type[_coconut_typevar_A_7]) -> IO[Maybe[_coconut_typevar_A_7]]:  #235 (line in Coconut source)
    """
    decode :: FromEnv a => IO (Maybe a)
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(decodeEnv(tp).__fmap__)(_coconut_partial(either, const(nothing), Just))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #235 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def decodeWithDefaults(default: _coconut_typevar_A_8) -> IO[_coconut_typevar_A_8]:  #242 (line in Coconut source)
    """
    decodeWithDefaults :: FromEnv a => a -> IO a
    -- with the default's fields for the variables that aren't there
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runEnv(fromEnv(type(default), Just(default))), _coconut_partial(either, _coconut_base_compose(ValueError, (throwIO, 0, False)), pure))  #247 (line in Coconut source)


# Setting them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithDefaults)  #242 (line in Coconut source)


if TYPE_CHECKING:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    def toEnv(x: T.Any) -> EnvList:  #253 (line in Coconut source)
        """
    toEnv :: ToEnv a => a -> EnvList a
    -- overridden by the __toEnv__ method; the variables that fromEnv would
    --  read a data type's fields from
    """  #253 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    @_coconut_tco  #253 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'EnvList'})  #258 (line in Coconut source)
    def toEnv(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #253 (line in Coconut source)
        """
    toEnv :: ToEnv a => a -> EnvList a
    -- overridden by the __toEnv__ method; the variables that fromEnv would
    --  read a data type's fields from
    """  #253 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #253 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #253 (line in Coconut source)

        if TYPE_CHECKING:  #253 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #253 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #253 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #253 (line in Coconut source)
        if not _coconut_match_check_5:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #260 (line in Coconut source)
                x = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #260 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  #260 (line in Coconut source)
                if not _coconut_match_kwargs:  #260 (line in Coconut source)
                    _coconut_match_check_5 = True  #260 (line in Coconut source)
            if _coconut_match_check_5:  #260 (line in Coconut source)
                x = _coconut_match_set_name_x  #260 (line in Coconut source)
                if (defines)(x, "__toEnv__"):  #260 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toEnv__"))()  #260 (line in Coconut source)
                else:  #260 (line in Coconut source)
                    _coconut_match_check_5 = False  #260 (line in Coconut source)

        if not _coconut_match_check_5:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #261 (line in Coconut source)
                x = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #261 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_5 = True  #261 (line in Coconut source)
            if _coconut_match_check_5:  #261 (line in Coconut source)
                x = _coconut_match_set_name_x  #261 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #261 (line in Coconut source)

                    return EnvList([envVar(_variable(defOption, name), getattr(x, name)) for name in x._fields])  #262 (line in Coconut source)
                else:  #261 (line in Coconut source)
                    _coconut_match_check_5 = False  #261 (line in Coconut source)

        if not _coconut_match_check_5:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #263 (line in Coconut source)
                x = _coconut_sentinel  #263 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #263 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_5 = True  #263 (line in Coconut source)
            if _coconut_match_check_5:  #263 (line in Coconut source)
                x = _coconut_match_set_name_x  #263 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ToEnv", x)  #263 (line in Coconut source)



        if _coconut_match_check_5 is False:  #253 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnv:', _coconut_match_args, _coconut_match_kwargs)  #253 (line in Coconut source)




@_coconut_tco  #266 (line in Coconut source)
def _setting(func: _coconut.typing.Callable[[EnvVar], IO[Unit]], variables: EnvList) -> IO[Either[str, Unit]]:  #266 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(either, _coconut_base_compose(str, (Left, 0, False)), Right), try_(mapM_(func, variables.variables), OSError))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #266 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def setEnvironment(variables: EnvList) -> IO[Either[str, Unit]]:  #270 (line in Coconut source)
    """
    setEnvironment :: EnvList a -> IO (Either String ())
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(_setting)(lambda v: setEnv(v.variableName, v.variableValue), variables)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvironment)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def setEnvironment_(x: T.Any) -> IO[Either[str, Unit]]:  #277 (line in Coconut source)
    """
    setEnvironment' :: ToEnv a => a -> IO (Either String ())
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(setEnvironment)(toEnv(x))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvironment_)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def unsetEnvironment(variables: EnvList) -> IO[Either[str, Unit]]:  #284 (line in Coconut source)
    """
    unsetEnvironment :: EnvList a -> IO (Either String ())
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_setting)(lambda v: unsetEnv(v.variableName), variables)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsetEnvironment)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def unsetEnvironment_(x: T.Any) -> IO[Either[str, Unit]]:  #291 (line in Coconut source)
    """
    unsetEnvironment' :: ToEnv a => a -> IO (Either String ())
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(unsetEnvironment)(toEnv(x))  #295 (line in Coconut source)


#: showEnv :: IO ()
#: -- prints every variable
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsetEnvironment_)  #291 (line in Coconut source)


showEnv: IO[Unit] = (bind)(getEnvironment, _coconut_partial(mapM_, print))  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)


__all__ = [  #303 (line in Coconut source)
    "EnvVar",  #304 (line in Coconut source)
    "EnvList",  #305 (line in Coconut source)
    "makeEnv",  #306 (line in Coconut source)
    "Option",  #307 (line in Coconut source)
    "defOption",  #308 (line in Coconut source)
    "toVar",  #309 (line in Coconut source)
    "fromVar",  #310 (line in Coconut source)
    "env",  #311 (line in Coconut source)
    "envMaybe",  #312 (line in Coconut source)
    "gFromEnvCustom",  #313 (line in Coconut source)
    "fromEnv",  #314 (line in Coconut source)
    "runEnv",  #315 (line in Coconut source)
    "decodeEnv",  #316 (line in Coconut source)
    "decode",  #317 (line in Coconut source)
    "decodeWithDefaults",  #318 (line in Coconut source)
    "toEnv",  #319 (line in Coconut source)
    "setEnvironment",  #320 (line in Coconut source)
    "setEnvironment_",  #321 (line in Coconut source)
    "unsetEnvironment",  #322 (line in Coconut source)
    "unsetEnvironment_",  #323 (line in Coconut source)
    "showEnv",  #324 (line in Coconut source)
    "envVar"]  #325 (line in Coconut source)
