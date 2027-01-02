#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x264a79b5

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import os as _os  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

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
from prelude.Data.Yaml import decodeEither_  #37 (line in Coconut source)
from prelude.Data.Yaml.Include import decodeFileEither  #38 (line in Coconut source)
from prelude.Data.Yaml.Internal import LoadSettingsException  #39 (line in Coconut source)
from prelude.System.Environment import getArgs  #40 (line in Coconut source)
from prelude.typevars import TypeForm  #41 (line in Coconut source)


class _coconut_union_EnvUsage(_coconut.union_base):  #44 (line in Coconut source)
    """
    data EnvUsage
    -- how to use environment variables: ignoreEnv, useEnv, requireEnv,
    --  useCustomEnv, or requireCustomEnv
    """  #49 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_IgnoreEnv], _coconut.typing.Type[_UseEnv], _coconut.typing.Type[_RequireEnv], _coconut.typing.Type[_UseCustomEnv], _coconut.typing.Type[_RequireCustomEnv]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EnvUsage]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('_IgnoreEnv', '_UseEnv', '_RequireEnv', '_UseCustomEnv', '_RequireCustomEnv')  #44 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EnvUsage = _coconut.class_named(_coconut_py_str('EnvUsage'))(_coconut_union_EnvUsage)  #44 (line in Coconut source)
class _IgnoreEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_IgnoreEnv", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _UseEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_UseEnv", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _RequireEnv(_coconut_union_EnvUsage, _coconut.collections.namedtuple("_RequireEnv", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class _UseCustomEnv(_coconut_union_EnvUsage, _coconut.NamedTuple("_UseCustomEnv", [("env", 'T.Mapping[str, str]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('env',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        env: T.Mapping[str, str]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env',))  #53 (line in Coconut source)
class _RequireCustomEnv(_coconut_union_EnvUsage, _coconut.NamedTuple("_RequireCustomEnv", [("env", 'T.Mapping[str, str]')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('env',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        env: T.Mapping[str, str]  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (env,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('env',))  #54 (line in Coconut source)


#: ignoreEnv :: EnvUsage
#: -- only the defaults in the files
if TYPE_CHECKING:  #44 (line in Coconut source)
    EnvUsage: _coconut.typing.TypeAlias = _IgnoreEnv | _UseEnv | _RequireEnv | _UseCustomEnv | _RequireCustomEnv  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_EnvUsage.__union_variants__ = (_IgnoreEnv, _UseEnv, _RequireEnv, _UseCustomEnv, _RequireCustomEnv)  #44 (line in Coconut source)
    _coconut_union_EnvUsage.__union__ = _coconut_union_EnvUsage  #44 (line in Coconut source)
    EnvUsage = _coconut_union_EnvUsage  #44 (line in Coconut source)

ignoreEnv: EnvUsage = _IgnoreEnv()  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

#: useEnv :: EnvUsage
#: -- environment variables, or the defaults of ones that aren't set
useEnv: EnvUsage = _UseEnv()  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)

#: requireEnv :: EnvUsage
#: -- environment variables, which are null if they aren't set, even with defaults
requireEnv: EnvUsage = _RequireEnv()  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


def useCustomEnv(env: T.Mapping[str, str]) -> EnvUsage:  #70 (line in Coconut source)
    """
    useCustomEnv :: KeyMap Text -> EnvUsage
    -- useEnv with these instead of the actual environment variables
    """  #74 (line in Coconut source)
    return _UseCustomEnv(env)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useCustomEnv)  #70 (line in Coconut source)


def requireCustomEnv(env: T.Mapping[str, str]) -> EnvUsage:  #78 (line in Coconut source)
    """
    requireCustomEnv :: KeyMap Text -> EnvUsage
    """  #81 (line in Coconut source)
    return _RequireCustomEnv(env)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requireCustomEnv)  #78 (line in Coconut source)


if TYPE_CHECKING:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def applyEnvValue(required: bool, env: T.Mapping[str, str], v: Value) -> Value:  #85 (line in Coconut source)
        """
    applyEnvValue :: Bool -> KeyMap Text -> Value -> Value
    -- puts in these environment variables, and the defaults unless they're required
    """  #85 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, String, 'String', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #92 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(Object)(  #91 (line in Coconut source)
                v))[0]  #92 (line in Coconut source)
            return Object(  #91 (line in Coconut source)
                frozendict({k: applyEnvValue(required, env, v) for k, v in items.items()}))  #92 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #94 (line in Coconut source)
            elems = _coconut.data_fields_tuple(_coconut.fields_of(Array)(v))[0]  #94 (line in Coconut source)
            return Array(  #94 (line in Coconut source)
                tuple((applyEnvValue(required, env, elem) for elem in elems)))  #95 (line in Coconut source)
        if _coconut.isinstance(v, String):  #97 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(String)(v))[0]  #97 (line in Coconut source)
            if text.startswith("_env:"):  #97 (line in Coconut source)
                name, colon, default = text[5:].partition(":")  #98 (line in Coconut source)
                fallback = _parsed(default) if colon else Null()  #99 (line in Coconut source)
                if name in env:  #100 (line in Coconut source)
                    # with a default that's a string, so is the variable, even if it's a number
                    return (  #102 (line in Coconut source)
                        String(env[name])  #103 (line in Coconut source)
                        if colon and (isinstance)(fallback, String)  #104 (line in Coconut source)
                        else _parsed(env[name]))  #105 (line in Coconut source)
                return Null() if required else fallback  #107 (line in Coconut source)
        _coconut_case_v_0 = _coconut_sentinel  #108 (line in Coconut source)
        return _coconut_case_v_0  #108 (line in Coconut source)


else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 required, env, v', {"required": 'bool', "env": 'T.Mapping[str, str]', "v": 'Value', "return": 'Value'})  #85 (line in Coconut source)
    def applyEnvValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    applyEnvValue :: Bool -> KeyMap Text -> Value -> Value
    -- puts in these environment variables, and the defaults unless they're required
    """  #85 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #91 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #91 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object)):  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Object, 'Object', 1)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_1[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #91 (line in Coconut source)
                        _coconut_match_check_0 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Object, 'Object', 1, ())  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                required = _coconut_match_set_name_required  #91 (line in Coconut source)
                env = _coconut_match_set_name_env  #91 (line in Coconut source)
                items = _coconut_match_set_name_items  #91 (line in Coconut source)

                return _coconut_tail_call_of(Object)(  #91 (line in Coconut source)
                    frozendict({k: applyEnvValue(required, env, v) for k, v in items.items()}))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #94 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #94 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Array, 'Array', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_3[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_0 = True  #94 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #94 (line in Coconut source)
                        _coconut_match_check_0 = None  #94 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Array, 'Array', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                required = _coconut_match_set_name_required  #94 (line in Coconut source)
                env = _coconut_match_set_name_env  #94 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #94 (line in Coconut source)

                return _coconut_tail_call_of(Array)(  #94 (line in Coconut source)
                    tuple((applyEnvValue(required, env, elem) for elem in elems)))  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("required" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_required = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[1]  #97 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #97 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, String, 'String', 1)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #97 (line in Coconut source)
                        _coconut_match_check_0 = None  #97 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, String, 'String', 1, ())  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                required = _coconut_match_set_name_required  #97 (line in Coconut source)
                env = _coconut_match_set_name_env  #97 (line in Coconut source)
                text = _coconut_match_set_name_text  #97 (line in Coconut source)
                if text.startswith("_env:"):  #97 (line in Coconut source)

                    name, colon, default = text[5:].partition(":")  #98 (line in Coconut source)
                    fallback = _parsed(default) if colon else Null()  #99 (line in Coconut source)
                    if name in env:  #100 (line in Coconut source)

                        if colon and (isinstance)(fallback, String):  #104 (line in Coconut source)
                            return _coconut_tail_call_of(String)(env[name])  #104 (line in Coconut source)
                        return _coconut_tail_call_of(_parsed)(env[name])  #105 (line in Coconut source)
                    if required:  #107 (line in Coconut source)
                        return _coconut_tail_call_of(Null)()  #107 (line in Coconut source)
                    return fallback  #107 (line in Coconut source)
                else:  #97 (line in Coconut source)
                    _coconut_match_check_0 = False  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #108 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_6  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                v = _coconut_match_set_name_v  #108 (line in Coconut source)

                return v  #108 (line in Coconut source)



        if not _coconut_match_check_0:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyEnvValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #85 (line in Coconut source)




@_coconut_tco  #111 (line in Coconut source)
def _parsed(text: str) -> Value:  #111 (line in Coconut source)
    """The value that some YAML is, or its text if it isn't any."""  #112 (line in Coconut source)
    _coconut_case_match_to_0 = decodeEither_(Value, text)  #113 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
    if TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_match_set_name_value = _coconut.unmatched  #114 (line in Coconut source)
        value = _coconut.unmatched  #114 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #114 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #114 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_7[0]  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
    if _coconut_case_match_check_0:  #114 (line in Coconut source)
        value = _coconut_match_set_name_value  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
        return value  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        return _coconut_tail_call_of(String)(text)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #111 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def getCurrentEnv() -> IO[T.Mapping[str, str]]:  #120 (line in Coconut source)
    """
    getCurrentEnv :: IO (KeyMap Text)
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: dict(_os.environ))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCurrentEnv)  #120 (line in Coconut source)


def applyCurrentEnv(required: bool, v: Value) -> IO[Value]:  #127 (line in Coconut source)
    """
    applyCurrentEnv :: Bool -> Value -> IO Value
    """  #130 (line in Coconut source)
    return (fmap)(_coconut_complex_partial(applyEnvValue, {0: required, 2: v}, 3, ()), getCurrentEnv())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyCurrentEnv)  #127 (line in Coconut source)


if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _merged(first: Value, second: Value) -> Value:  #134 (line in Coconut source)
        """Two sets of settings, where the first ones win."""  #134 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(first, Object) and _coconut.isinstance(second, Object):  #137 (line in Coconut source)
            xs = _coconut.data_fields_tuple(_coconut.fields_of(Object)(first))[0]  #137 (line in Coconut source)
            ys = _coconut.data_fields_tuple(_coconut.fields_of(Object)(second))[0]  #137 (line in Coconut source)
            return Object(  #138 (line in Coconut source)
                frozendict(  #139 (line in Coconut source)
                    {**ys, **{k: _merged(x, ys[k]) if k in ys else x for k, x in xs.items()}}))  #140 (line in Coconut source)
        return first  #143 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('2 first, second', {"first": 'Value', "second": 'Value', "return": 'Value'})  #134 (line in Coconut source)
    def _merged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """Two sets of settings, where the first ones win."""  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2:  #137 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #137 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))) and (_coconut.isinstance(_coconut_match_temp_9, Object if TYPE_CHECKING or _coconut_type(Object) is _coconut_type else _coconut_checkable(Object))):  #137 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Object, 'Object', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Object, 'Object', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None):  #137 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #137 (line in Coconut source)
                        _coconut_match_set_name_ys = _coconut_match_temp_11[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #137 (line in Coconut source)
                        _coconut_match_check_1 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Object, 'Object', 1, ())  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #137 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #137 (line in Coconut source)

                return _coconut_tail_call_of(Object)(  #138 (line in Coconut source)
                    frozendict(  #139 (line in Coconut source)
                        {**ys, **{k: _merged(x, ys[k]) if k in ys else x for k, x in xs.items()}}))  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("first" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[0]  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                first = _coconut_match_set_name_first  #143 (line in Coconut source)

                return first  #143 (line in Coconut source)



        if not _coconut_match_check_1:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _merged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #134 (line in Coconut source)




if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _with_env(usage: EnvUsage, v: Value) -> IO[Value]:  #146 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #146 (line in Coconut source)
            if _coconut.isinstance(usage, _IgnoreEnv) or _coconut.isinstance(usage, _UseEnv) or _coconut.isinstance(usage, _RequireEnv) or _coconut.isinstance(usage, _UseCustomEnv) or _coconut.isinstance(usage, _RequireCustomEnv):  #146 (line in Coconut source)
                pass  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(usage)  #146 (line in Coconut source)
        if _coconut.isinstance(usage, _IgnoreEnv):  #148 (line in Coconut source)
            return pure(applyEnvValue(False, {}, v))  #148 (line in Coconut source)
        if _coconut.isinstance(usage, _UseEnv):  #149 (line in Coconut source)
            return applyCurrentEnv(False, v)  #149 (line in Coconut source)
        if _coconut.isinstance(usage, _RequireEnv):  #150 (line in Coconut source)
            return applyCurrentEnv(True, v)  #150 (line in Coconut source)
        if _coconut.isinstance(usage, _UseCustomEnv):  #151 (line in Coconut source)
            _coconut_case_env_0 = usage.env  #151 (line in Coconut source)
            return pure(applyEnvValue(False, _coconut_case_env_0, v))  #151 (line in Coconut source)
        if _coconut.isinstance(usage, _RequireCustomEnv):  #152 (line in Coconut source)
            _coconut_case_env_1 = usage.env  #152 (line in Coconut source)
            return pure(applyEnvValue(True, _coconut_case_env_1, v))  #152 (line in Coconut source)


        raise _coconut.NotImplementedError  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('1 usage, v', {"usage": 'EnvUsage', "v": 'Value', "return": 'IO[Value]'})  #146 (line in Coconut source)
    def _with_env(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
        if not _coconut_match_check_2:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _IgnoreEnv):  #148 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _IgnoreEnv and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, _IgnoreEnv, '_IgnoreEnv', 0)  #148 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_13  #148 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
            if _coconut_match_check_2:  #148 (line in Coconut source)
                v = _coconut_match_set_name_v  #148 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(False, {}, v))  #148 (line in Coconut source)

        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #149 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _UseEnv):  #149 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _UseEnv and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, _UseEnv, '_UseEnv', 0)  #149 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_16  #149 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                v = _coconut_match_set_name_v  #149 (line in Coconut source)

                return _coconut_tail_call_of(applyCurrentEnv)(False, v)  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #150 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, _RequireEnv):  #150 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is _RequireEnv and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, _RequireEnv, '_RequireEnv', 0)  #150 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_19  #150 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                v = _coconut_match_set_name_v  #150 (line in Coconut source)

                return _coconut_tail_call_of(applyCurrentEnv)(True, v)  #150 (line in Coconut source)

        if not _coconut_match_check_2:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #151 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _UseCustomEnv):  #151 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _UseCustomEnv and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _UseCustomEnv, '_UseCustomEnv', 1)  #151 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_22  #151 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_23[0]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_2 = True  #151 (line in Coconut source)
            if _coconut_match_check_2:  #151 (line in Coconut source)
                env = _coconut_match_set_name_env  #151 (line in Coconut source)
                v = _coconut_match_set_name_v  #151 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(False, env, v))  #151 (line in Coconut source)

        if not _coconut_match_check_2:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #152 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _RequireCustomEnv):  #152 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is _RequireCustomEnv and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, _RequireCustomEnv, '_RequireCustomEnv', 1)  #152 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_25  #152 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_26[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                env = _coconut_match_set_name_env  #152 (line in Coconut source)
                v = _coconut_match_set_name_v  #152 (line in Coconut source)

                return _coconut_tail_call_of(pure)(applyEnvValue(True, env, v))  #152 (line in Coconut source)



        if _coconut_match_check_2 is False:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_env', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #156 (line in Coconut source)

@do  #155 (line in Coconut source)
@_coconut_lazy_annotated  #156 (line in Coconut source)
async def loadYamlSettings(  #156 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #157 (line in Coconut source)
    paths: _coconut.typing.Sequence[str],  #158 (line in Coconut source)
    defaults: _coconut.typing.Sequence[T.Any],  #159 (line in Coconut source)
    usage: EnvUsage  #160 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #161 (line in Coconut source)
    """
    loadYamlSettings :: FromJSON settings => [FilePath] -> [Value] -> EnvUsage -> IO settings
    -- the files' settings, and then these (as values, or anything with a
    --  JSON conversion); the first ones win. The files can include others.
    """  #166 (line in Coconut source)
    values = await traverse(_load, list(paths))  #167 (line in Coconut source)
    _coconut_case_match_to_1 = [*values, *map(toJSON, defaults)]  #168 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
    if TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #169 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #169 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 0):  #169 (line in Coconut source)
        _coconut_case_match_check_1 = True  #169 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #169 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
        return throwIO(ValueError("loadYamlSettings: No configuration provided"))  #170 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #171 (line in Coconut source)
        found = _coconut_case_match_to_1  #171 (line in Coconut source)
        settled = await _with_env(usage, reduce(_merged, found))  #172 (line in Coconut source)
        return _converted(_with_path_prefix(parseJSON(tp, settled)))  #173 (line in Coconut source)



@do  #176 (line in Coconut source)
@_coconut_lazy_annotated  #177 (line in Coconut source)
async def _load(path: str) -> IO[Value]:  #177 (line in Coconut source)
    _coconut_case_match_to_2 = await decodeFileEither(Value, path)  #178 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #179 (line in Coconut source)
    if TYPE_CHECKING:  #179 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #179 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #179 (line in Coconut source)
        err = _coconut.unmatched  #179 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #179 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #179 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_27[0]  #179 (line in Coconut source)
            _coconut_case_match_check_2 = True  #179 (line in Coconut source)
    if _coconut_case_match_check_2:  #179 (line in Coconut source)
        err = _coconut_match_set_name_err  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #179 (line in Coconut source)
        return throwIO(LoadSettingsException(path, err))  #180 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING:  #181 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #181 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #181 (line in Coconut source)
            value = _coconut.unmatched  #181 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #181 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #181 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_28[0]  #181 (line in Coconut source)
                _coconut_case_match_check_2 = True  #181 (line in Coconut source)
        if _coconut_case_match_check_2:  #181 (line in Coconut source)
            value = _coconut_match_set_name_value  #181 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #181 (line in Coconut source)
            return pure(value)  #182 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #178 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #178 (line in Coconut source)
                _coconut.match_already_handled()  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #178 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #178 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _converted(result: Either[str, T.Any]) -> IO[T.Any]:  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(result)  #185 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #187 (line in Coconut source)
            message = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #187 (line in Coconut source)
            return throwIO(  #187 (line in Coconut source)
                ValueError("Could not convert to expected type: " + message))  #188 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #190 (line in Coconut source)
            settings = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #190 (line in Coconut source)
            return pure(settings)  #190 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[str, T.Any]', "return": 'IO[T.Any]'})  #185 (line in Coconut source)
    def _converted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_3:  #187 (line in Coconut source)
            if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #187 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #187 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_30[0]  #187 (line in Coconut source)
                        if not _coconut_match_kwargs:  #187 (line in Coconut source)
                            _coconut_match_check_3 = True  #187 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #187 (line in Coconut source)
                        _coconut_match_check_3 = None  #187 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_29, Left, 'Left', 1, ())  #187 (line in Coconut source)
            if _coconut_match_check_3:  #187 (line in Coconut source)
                message = _coconut_match_set_name_message  #187 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(  #187 (line in Coconut source)
                    ValueError("Could not convert to expected type: " + message))  #188 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #190 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_settings = _coconut_match_temp_32[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_3 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #190 (line in Coconut source)
                        _coconut_match_check_3 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_31, Right, 'Right', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                settings = _coconut_match_set_name_settings  #190 (line in Coconut source)

                return _coconut_tail_call_of(pure)(settings)  #190 (line in Coconut source)



        if not _coconut_match_check_3:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #185 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #194 (line in Coconut source)

@do  #193 (line in Coconut source)
@_coconut_lazy_annotated  #194 (line in Coconut source)
async def loadYamlSettingsArgs(  #194 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #195 (line in Coconut source)
    defaults: _coconut.typing.Sequence[T.Any],  #196 (line in Coconut source)
    usage: EnvUsage  #197 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_1]:  #198 (line in Coconut source)
    """
    loadYamlSettingsArgs :: FromJSON settings => [Value] -> EnvUsage -> IO settings
    -- loadYamlSettings with the files that the program's arguments name
    """  #202 (line in Coconut source)
    paths = await getArgs  #203 (line in Coconut source)
    return loadYamlSettings(tp, paths, defaults, usage)  #204 (line in Coconut source)



__all__ = [  #207 (line in Coconut source)
    "loadYamlSettings",  #208 (line in Coconut source)
    "loadYamlSettingsArgs",  #209 (line in Coconut source)
    "EnvUsage",  #210 (line in Coconut source)
    "ignoreEnv",  #211 (line in Coconut source)
    "useEnv",  #212 (line in Coconut source)
    "requireEnv",  #213 (line in Coconut source)
    "useCustomEnv",  #214 (line in Coconut source)
    "requireCustomEnv",  #215 (line in Coconut source)
    "applyCurrentEnv",  #216 (line in Coconut source)
    "getCurrentEnv",  #217 (line in Coconut source)
    "applyEnvValue"]  #218 (line in Coconut source)
