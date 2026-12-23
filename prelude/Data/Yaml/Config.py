#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x70e9f9b3

# Compiled with Coconut version 3.4.0-post_dev25
# This file was compiled from ../../../prelude-source/Data/Yaml/Config.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Yaml.Config (the yaml package): settings from YAML files, defaults, and
environment variables. In a file, "_env:NAME:default" stands for the
environment variable NAME, or for the default without one:

    # settings.yaml
    port: "_env:PORT:3000"
    database:
      user: "_env:PGUSER:app"

    from prelude.Data.Yaml.Config import loadYamlSettings, useEnv

    loadYamlSettings(Settings, ["local.yaml", "settings.yaml"], [], useEnv)

Files that come first take precedence, and the fields of mappings are merged.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev25', '39', True)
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



import os as _os  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.foldable import traverse  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)
from prelude.Data.Aeson import Array  #27 (line in Coconut source)
from prelude.Data.Aeson import Null  #27 (line in Coconut source)
from prelude.Data.Aeson import Object  #27 (line in Coconut source)
from prelude.Data.Aeson import String  #27 (line in Coconut source)
from prelude.Data.Aeson import Value  #27 (line in Coconut source)
from prelude.Data.Aeson import _with_path_prefix  #27 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #27 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #27 (line in Coconut source)
from prelude.Data.Yaml import decodeEither_  #28 (line in Coconut source)
from prelude.Data.Yaml.Include import decodeFileEither  #29 (line in Coconut source)
from prelude.Data.Yaml.Internal import LoadSettingsException  #30 (line in Coconut source)
from prelude.System.Environment import getArgs  #31 (line in Coconut source)


class _coconut_union_EnvUsage(_coconut.union_base):  #34 (line in Coconut source)
    """
    data EnvUsage
    -- how to use environment variables: ignoreEnv, useEnv, requireEnv,
    --  useCustomEnv, or requireCustomEnv
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_IgnoreEnv], _coconut.typing.Type[_UseEnv], _coconut.typing.Type[_RequireEnv], _coconut.typing.Type[_UseCustomEnv], _coconut.typing.Type[_RequireCustomEnv]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EnvUsage]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('_IgnoreEnv', '_UseEnv', '_RequireEnv', '_UseCustomEnv', '_RequireCustomEnv')  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EnvUsage'))(_coconut_union_EnvUsage)  #34 (line in Coconut source)
class _IgnoreEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_IgnoreEnv", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class _UseEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_UseEnv", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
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
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class _RequireEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_RequireEnv", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class _UseCustomEnv(_coconut_union_EnvUsage, _coconut.typing.NamedTuple("_UseCustomEnv", [("env", 'T.Mapping[str, str]')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('env',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        env: T.Mapping[str, str]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env',))  #43 (line in Coconut source)
class _RequireCustomEnv(_coconut_union_EnvUsage, _coconut.typing.NamedTuple("_RequireCustomEnv", [("env", 'T.Mapping[str, str]')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('env',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        env: T.Mapping[str, str]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env',))  #44 (line in Coconut source)


#: ignoreEnv :: EnvUsage
#: -- only the defaults in the files
if TYPE_CHECKING:  #34 (line in Coconut source)
    EnvUsage = _IgnoreEnv | _UseEnv | _RequireEnv | _UseCustomEnv | _RequireCustomEnv  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_EnvUsage.__union_variants__ = (_IgnoreEnv, _UseEnv, _RequireEnv, _UseCustomEnv, _RequireCustomEnv)  #34 (line in Coconut source)
    _coconut_union_EnvUsage.__union__ = _coconut_union_EnvUsage  #34 (line in Coconut source)
    EnvUsage = _coconut_union_EnvUsage  #34 (line in Coconut source)

ignoreEnv: EnvUsage = _IgnoreEnv()  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: useEnv :: EnvUsage
#: -- environment variables, or the defaults of ones that aren't set
useEnv: EnvUsage = _UseEnv()  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)

#: requireEnv :: EnvUsage
#: -- environment variables, which are null if they aren't set, even with defaults
requireEnv: EnvUsage = _RequireEnv()  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


def useCustomEnv(env: T.Mapping[str, str]) -> EnvUsage:  #60 (line in Coconut source)
    """
    useCustomEnv :: KeyMap Text -> EnvUsage
    -- useEnv with these instead of the actual environment variables
    """  #64 (line in Coconut source)
    return _UseCustomEnv(env)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useCustomEnv)  #60 (line in Coconut source)


def requireCustomEnv(env: T.Mapping[str, str]) -> EnvUsage:  #68 (line in Coconut source)
    """
    requireCustomEnv :: KeyMap Text -> EnvUsage
    """  #71 (line in Coconut source)
    return _RequireCustomEnv(env)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireCustomEnv)  #68 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    def applyEnvValue(required: bool, env: T.Mapping[str, str], v: Value) -> Value:  #75 (line in Coconut source)
        """
    applyEnvValue :: Bool -> KeyMap Text -> Value -> Value
    -- puts in these environment variables, and the defaults unless they're required
    """  #75 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_tco  #75 (line in Coconut source)
    @_coconut_match_params('0 required, env, v', {"required": 'bool', "env": 'T.Mapping[str, str]', "v": 'Value', "return": 'Value'})  #79 (line in Coconut source)
    def applyEnvValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)
        """
    applyEnvValue :: Bool -> KeyMap Text -> Value -> Value
    -- puts in these environment variables, and the defaults unless they're required
    """  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #75 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #81 (line in Coconut source)
                required = _coconut_sentinel  #81 (line in Coconut source)
                env = _coconut_sentinel  #81 (line in Coconut source)
                items = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #81 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #81 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Object):  #81 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Object, 'Object', 1)  # type: _coconut.matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                required = _coconut_match_set_name_required  #81 (line in Coconut source)
                env = _coconut_match_set_name_env  #81 (line in Coconut source)
                items = _coconut_match_set_name_items  #81 (line in Coconut source)

                return _coconut_tail_call_of(Object)(  #81 (line in Coconut source)
                    frozendict({k: applyEnvValue(required, env, v) for k, v in items.items()}))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #84 (line in Coconut source)
                required = _coconut_sentinel  #84 (line in Coconut source)
                env = _coconut_sentinel  #84 (line in Coconut source)
                elems = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array):  #84 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Array, 'Array', 1)  # type: _coconut.matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #84 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_3[0]  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                required = _coconut_match_set_name_required  #84 (line in Coconut source)
                env = _coconut_match_set_name_env  #84 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #84 (line in Coconut source)

                return _coconut_tail_call_of(Array)(tuple((applyEnvValue(required, env, elem) for elem in elems)))  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #85 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #85 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #85 (line in Coconut source)
                required = _coconut_sentinel  #85 (line in Coconut source)
                env = _coconut_sentinel  #85 (line in Coconut source)
                text = _coconut_sentinel  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #85 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, String):  #85 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, String, 'String', 1)  # type: _coconut.matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                required = _coconut_match_set_name_required  #85 (line in Coconut source)
                env = _coconut_match_set_name_env  #85 (line in Coconut source)
                text = _coconut_match_set_name_text  #85 (line in Coconut source)
                if text.startswith("_env:"):  #85 (line in Coconut source)

                    name, colon, default = text[5:].partition(":")  #86 (line in Coconut source)
                    fallback = _parsed(default) if colon else Null()  #87 (line in Coconut source)
                    if name in env:  #88 (line in Coconut source)
# with a default that's a string, so is the variable, even if it's a number
                        if colon and (isinstance)(fallback, String):  #90 (line in Coconut source)
                            return _coconut_tail_call_of(String)(env[name])  #90 (line in Coconut source)
                        return _coconut_tail_call_of(_parsed)(env[name])  #90 (line in Coconut source)
                    if required:  #91 (line in Coconut source)
                        return _coconut_tail_call_of(Null)()  #91 (line in Coconut source)
                    return fallback  #91 (line in Coconut source)
                else:  #85 (line in Coconut source)
                    _coconut_match_check_0 = False  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #92 (line in Coconut source)
                v = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #92 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_6  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                v = _coconut_match_set_name_v  #92 (line in Coconut source)

                return v  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyEnvValue:', _coconut_match_args)  #75 (line in Coconut source)




@_coconut_tco  #95 (line in Coconut source)
def _parsed(text: str) -> Value:  #95 (line in Coconut source)
    """The value that some YAML is, or its text if it isn't any."""  #96 (line in Coconut source)
    _coconut_case_match_to_0 = decodeEither_(Value, text)  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #98 (line in Coconut source)
        value = _coconut_sentinel  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #98 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut.matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_7[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        value = _coconut_match_set_name_value  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return value  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        return _coconut_tail_call_of(String)(text)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #95 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def getCurrentEnv() -> IO[T.Mapping[str, str]]:  #104 (line in Coconut source)
    """
    getCurrentEnv :: IO (KeyMap Text)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: dict(_os.environ))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCurrentEnv)  #104 (line in Coconut source)


def applyCurrentEnv(required: bool, v: Value) -> IO[Value]:  #111 (line in Coconut source)
    """
    applyCurrentEnv :: Bool -> Value -> IO Value
    """  #114 (line in Coconut source)
    return (fmap)(_coconut_complex_partial(applyEnvValue, {0: required, 2: v}, 3, ()), getCurrentEnv())  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCurrentEnv)  #111 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def _merged(first: Value, second: Value) -> Value:  #118 (line in Coconut source)
        """Two sets of settings, where the first ones win."""  #118 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('2 first, second', {"first": 'Value', "second": 'Value', "return": 'Value'})  #119 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """Two sets of settings, where the first ones win."""  #118 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_sentinel  #121 (line in Coconut source)
                xs = _coconut_sentinel  #121 (line in Coconut source)
                ys = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2:  #121 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #121 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Object)) and (_coconut.isinstance(_coconut_match_temp_9, Object)):  #121 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Object, 'Object', 1)  # type: _coconut.matched_fields  #121 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Object, 'Object', 1)  # type: _coconut.matched_fields  #121 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #121 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_11[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #121 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #121 (line in Coconut source)

                return _coconut_tail_call_of(Object)(frozendict({**ys, **{k: _merged(x, ys[k]) if k in ys else x for k, x in xs.items()}}))  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #123 (line in Coconut source)
                first = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("first" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[0]  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                first = _coconut_match_set_name_first  #123 (line in Coconut source)

                return first  #123 (line in Coconut source)



        if _coconut_match_check_1 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged:', _coconut_match_args)  #118 (line in Coconut source)




if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def _with_env(usage: EnvUsage, v: Value) -> IO[Value]:  #126 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #126 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(usage: EnvUsage, v: Value) -> None:  #126 (line in Coconut source)
        if _coconut.isinstance(usage, _IgnoreEnv) or _coconut.isinstance(usage, _UseEnv) or _coconut.isinstance(usage, _RequireEnv) or _coconut.isinstance(usage, _UseCustomEnv) or _coconut.isinstance(usage, _RequireCustomEnv):  #126 (line in Coconut source)
            pass  #126 (line in Coconut source)
        else:  #126 (line in Coconut source)
            _coconut.match_must_be_total(usage)  #126 (line in Coconut source)

else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('1 usage, v', {"usage": 'EnvUsage', "v": 'Value', "return": 'IO[Value]'})  #127 (line in Coconut source)
    def _with_env(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #126 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_2:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #128 (line in Coconut source)
                v = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _IgnoreEnv):  #128 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _IgnoreEnv and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _IgnoreEnv, '_IgnoreEnv', 0)  #128 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_13  #128 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_2 = True  #128 (line in Coconut source)
            if _coconut_match_check_2:  #128 (line in Coconut source)
                v = _coconut_match_set_name_v  #128 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(False, {}, v))  #128 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #129 (line in Coconut source)
                v = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _UseEnv):  #129 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _UseEnv and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, _UseEnv, '_UseEnv', 0)  #129 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16  #129 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                v = _coconut_match_set_name_v  #129 (line in Coconut source)

                return _coconut_tail_call_of(applyCurrentEnv)(False, v)  #129 (line in Coconut source)

        if not _coconut_match_check_2:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #130 (line in Coconut source)
                v = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _RequireEnv):  #130 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _RequireEnv and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, _RequireEnv, '_RequireEnv', 0)  #130 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #130 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_2 = True  #130 (line in Coconut source)
            if _coconut_match_check_2:  #130 (line in Coconut source)
                v = _coconut_match_set_name_v  #130 (line in Coconut source)

                return _coconut_tail_call_of(applyCurrentEnv)(True, v)  #130 (line in Coconut source)

        if not _coconut_match_check_2:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #131 (line in Coconut source)
                env = _coconut_sentinel  #131 (line in Coconut source)
                v = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _UseCustomEnv):  #131 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _UseCustomEnv and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _UseCustomEnv, '_UseCustomEnv', 1)  #131 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_22  #131 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_23[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_2 = True  #131 (line in Coconut source)
            if _coconut_match_check_2:  #131 (line in Coconut source)
                env = _coconut_match_set_name_env  #131 (line in Coconut source)
                v = _coconut_match_set_name_v  #131 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(False, env, v))  #131 (line in Coconut source)

        if not _coconut_match_check_2:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #132 (line in Coconut source)
                env = _coconut_sentinel  #132 (line in Coconut source)
                v = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #132 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _RequireCustomEnv):  #132 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _RequireCustomEnv and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, _RequireCustomEnv, '_RequireCustomEnv', 1)  #132 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_25  #132 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_26[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_2 = True  #132 (line in Coconut source)
            if _coconut_match_check_2:  #132 (line in Coconut source)
                env = _coconut_match_set_name_env  #132 (line in Coconut source)
                v = _coconut_match_set_name_v  #132 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(True, env, v))  #132 (line in Coconut source)



        if _coconut_match_check_2 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_env:', _coconut_match_args)  #126 (line in Coconut source)




@do  #135 (line in Coconut source)
async def loadYamlSettings(tp: T.Any, paths: _coconut.typing.Sequence[str], defaults: _coconut.typing.Sequence[T.Any], usage: EnvUsage) -> IO[T.Any]:  #136 (line in Coconut source)
    """
    loadYamlSettings :: FromJSON settings => [FilePath] -> [Value] -> EnvUsage -> IO settings
    -- the files' settings, and then these (as values, or anything with a
    --  JSON conversion); the first ones win. The files can include others.
    """  #141 (line in Coconut source)
    values = await traverse(_load, list(paths))  #142 (line in Coconut source)
    _coconut_case_match_to_1 = [*values, *map(toJSON, defaults)]  #143 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #144 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #144 (line in Coconut source)
        _coconut_case_match_check_1 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #144 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #144 (line in Coconut source)
        return throwIO(ValueError("loadYamlSettings: No configuration provided"))  #145 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #146 (line in Coconut source)
        found = _coconut_case_match_to_1  #146 (line in Coconut source)
        settled = await _with_env(usage, reduce(_merged, found))  #147 (line in Coconut source)
        return _converted(_with_path_prefix(parseJSON(tp, settled)))  #148 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadYamlSettings)  #135 (line in Coconut source)


@do  #151 (line in Coconut source)
async def _load(path: str) -> IO[Value]:  #152 (line in Coconut source)
    _coconut_case_match_to_2 = await decodeFileEither(Value, path)  #153 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #154 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #154 (line in Coconut source)
        err = _coconut_sentinel  #154 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left):  #154 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut.matched_fields  #154 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #154 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_27[0]  #154 (line in Coconut source)
            _coconut_case_match_check_2 = True  #154 (line in Coconut source)
    if _coconut_case_match_check_2:  #154 (line in Coconut source)
        err = _coconut_match_set_name_err  #154 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #154 (line in Coconut source)
        return throwIO(LoadSettingsException(path, err))  #155 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #156 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #156 (line in Coconut source)
            value = _coconut_sentinel  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right):  #156 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut.matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #156 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_28[0]  #156 (line in Coconut source)
                _coconut_case_match_check_2 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_2:  #156 (line in Coconut source)
            value = _coconut_match_set_name_value  #156 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #156 (line in Coconut source)
            return pure(value)  #157 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #153 (line in Coconut source)
                _coconut.match_already_handled()  #153 (line in Coconut source)
            else:  #153 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #153 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #151 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _converted(result: Either[str, T.Any]) -> IO[T.Any]:  #160 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #160 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(result: Either[str, T.Any]) -> None:  #160 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #160 (line in Coconut source)
            pass  #160 (line in Coconut source)
        else:  #160 (line in Coconut source)
            _coconut.match_must_be_total(result)  #160 (line in Coconut source)

else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[str, T.Any]', "return": 'IO[T.Any]'})  #161 (line in Coconut source)
    def _converted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #160 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        if not _coconut_match_check_3:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #162 (line in Coconut source)
                message = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Left):  #162 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut.matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_30[0]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_3 = True  #162 (line in Coconut source)
            if _coconut_match_check_3:  #162 (line in Coconut source)
                message = _coconut_match_set_name_message  #162 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(ValueError("Could not convert to expected type: " + message))  #162 (line in Coconut source)

        if not _coconut_match_check_3:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_settings = _coconut_sentinel  #163 (line in Coconut source)
                settings = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Right):  #163 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut.matched_fields  #163 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_32[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_3 = True  #163 (line in Coconut source)
            if _coconut_match_check_3:  #163 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #163 (line in Coconut source)

                return _coconut_tail_call_of(pure)(settings)  #163 (line in Coconut source)



        if _coconut_match_check_3 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted:', _coconut_match_args)  #160 (line in Coconut source)




@do  #166 (line in Coconut source)
async def loadYamlSettingsArgs(tp: T.Any, defaults: _coconut.typing.Sequence[T.Any], usage: EnvUsage) -> IO[T.Any]:  #167 (line in Coconut source)
    """
    loadYamlSettingsArgs :: FromJSON settings => [Value] -> EnvUsage -> IO settings
    -- loadYamlSettings with the files that the program's arguments name
    """  #171 (line in Coconut source)
    paths = await getArgs  #172 (line in Coconut source)
    return loadYamlSettings(tp, paths, defaults, usage)  #173 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadYamlSettingsArgs)  #166 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "loadYamlSettings",  #177 (line in Coconut source)
    "loadYamlSettingsArgs",  #178 (line in Coconut source)
    "EnvUsage",  #179 (line in Coconut source)
    "ignoreEnv",  #180 (line in Coconut source)
    "useEnv",  #181 (line in Coconut source)
    "requireEnv",  #182 (line in Coconut source)
    "useCustomEnv",  #183 (line in Coconut source)
    "requireCustomEnv",  #184 (line in Coconut source)
    "applyCurrentEnv",  #185 (line in Coconut source)
    "getCurrentEnv",  #186 (line in Coconut source)
    "applyEnvValue"]  #187 (line in Coconut source)
