#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbe2371fd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Hasql/Connection/Settings.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Connection.Settings: what to connect to, as a Monoid, in which the
settings on the right win:

    hostAndPort("localhost", 5432) <> dbname("app") <> user("me")
    connectionString("postgresql://me@localhost:5432/app")

What's not there is from the environment (PGHOST, …) or the usual.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.Database.PostgreSQL.LibPQ.Conninfo import ConninfoError  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import _from_uri  #13 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ.Conninfo import _settings  #13 (line in Coconut source)


class Settings(_coconut.NamedTuple("Settings", [("hosts", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]'), ("params", 'T.Mapping[str, str]')])):  #18 (line in Coconut source)
    """
    data Settings
    -- hosts, which are tried in order, with their ports, and everything else
    """  #25 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('hosts', 'params')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        hosts: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #18 (line in Coconut source)
        params: T.Mapping[str, str]  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hosts, params,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
    def __new__(cls,  #18 (line in Coconut source)
        hosts: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]=(),  #19 (line in Coconut source)
        params: T.Mapping[str, str]=frozendict()):  #20 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (hosts, params))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #18 (line in Coconut source)
        _field_defaults = {"hosts": __new__.__defaults__[0], "params": __new__.__defaults__[1]}  #18 (line in Coconut source)

    def __mappend__(self, other: Settings) -> Settings:  #27 (line in Coconut source)
        return Settings(  #28 (line in Coconut source)
            (*self.hosts, *other.hosts), frozendict({**self.params, **other.params}))  #29 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    def __mempty__() -> Settings:  #33 (line in Coconut source)
        return Settings()  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hosts', 'params'))  #33 (line in Coconut source)

def _param(name: str, value: str) -> Settings:  #36 (line in Coconut source)
    return Settings((), frozendict({name: value}))  #36 (line in Coconut source)


#: Hasql's own setting
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_param)  #36 (line in Coconut source)


_UNPREPARED = "no_prepared_statements"  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def noPreparedStatements(is_so: bool) -> Settings:  #43 (line in Coconut source)
    """
    noPreparedStatements :: Bool -> Settings
    -- runs every statement without preparing it, as proxies such as old
    --  versions of PgBouncer need
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(_param)(_UNPREPARED, "true" if is_so else "false")  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noPreparedStatements)  #43 (line in Coconut source)


def host(name: str) -> Settings:  #52 (line in Coconut source)
    """
    host :: Text -> Settings
    -- a name, an address, or the folder that a local server's socket is in
    """  #56 (line in Coconut source)
    return Settings(((name, ""),))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(host)  #52 (line in Coconut source)


def hostAndPort(name: str, port: int) -> Settings:  #60 (line in Coconut source)
    """
    hostAndPort :: Text -> Word16 -> Settings
    """  #63 (line in Coconut source)
    return Settings(((name, str(port)),))  #64 (line in Coconut source)


#: user :: Text -> Settings
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hostAndPort)  #60 (line in Coconut source)


user: _coconut.typing.Callable[[str], Settings] = _coconut_partial(_param, "user")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)

#: password :: Text -> Settings
password: _coconut.typing.Callable[[str], Settings] = _coconut_partial(_param, "password")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: dbname :: Text -> Settings
dbname: _coconut.typing.Callable[[str], Settings] = _coconut_partial(_param, "dbname")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: applicationName :: Text -> Settings
applicationName: _coconut.typing.Callable[[str], Settings] = _coconut_partial(_param, "application_name")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def other(name: str, value: str) -> Settings:  #80 (line in Coconut source)
    """
    other :: Text -> Text -> Settings
    -- any other of libpq's parameters, such as "sslmode"
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_param)(name, value)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(other)  #80 (line in Coconut source)


def connectionString(text: str) -> Settings:  #88 (line in Coconut source)
    """
    connectionString :: Text -> Settings
    -- settings from a URI, or from "host=localhost dbname=app". (Like
    --  Haskell's, it treats one that it can't read as empty)
    """  #93 (line in Coconut source)
    try:  #94 (line in Coconut source)
        is_uri = text.startswith(("postgres://", "postgresql://"))  #95 (line in Coconut source)
        found = _from_uri(text) if is_uri else _settings(text)  #96 (line in Coconut source)
    except ConninfoError:  #97 (line in Coconut source)
        return Settings()  #98 (line in Coconut source)
    hosts = found.get("host", "").split(",") if found.get("host") else []  #99 (line in Coconut source)
    ports = found.get("port", "").split(",")  #100 (line in Coconut source)
    return Settings(  #101 (line in Coconut source)
        tuple(  #102 (line in Coconut source)
            ((name, ports[i] if i < len(ports) else ports[-1])  #103 (line in Coconut source)
            for i, name in enumerate(hosts))),  #104 (line in Coconut source)
        frozendict({  #106 (line in Coconut source)
            name: value for name, value in found.items()  #107 (line in Coconut source)
            if name != "host" and not (hosts and name == "port")}))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectionString)  #88 (line in Coconut source)


def _prepares(settings: Settings) -> bool:  #113 (line in Coconut source)
    return settings.params.get(_UNPREPARED, "").lower() not in (  #114 (line in Coconut source)
        "1",  #115 (line in Coconut source)
        "true",  #116 (line in Coconut source)
        "t",  #117 (line in Coconut source)
        "yes",  #118 (line in Coconut source)
        "y",  #119 (line in Coconut source)
        "on")  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prepares)  #113 (line in Coconut source)


def _conninfo(settings: Settings) -> str:  #124 (line in Coconut source)
    """What libpq calls these settings."""  #125 (line in Coconut source)
    _coconut_where_hosts_0, _coconut_where_params_0 = settings  #127 (line in Coconut source)
    _coconut_where_all_params_0 = {  #128 (line in Coconut source)
        **{name: value for name, value in _coconut_where_params_0.items() if name != _UNPREPARED}, **({  #129 (line in Coconut source)
            "host": ",".join([_coconut_comp_name for _coconut_comp_name, _coconut_comp__ in _coconut_where_hosts_0]),  #131 (line in Coconut source)
            "port": ",".join([port or "5432" for _coconut_comp__, port in _coconut_where_hosts_0])} if _coconut_where_hosts_0 else {})}  #132 (line in Coconut source)


    return " ".join([f"{name}={_quoted(value)}" for name, value in _coconut_where_all_params_0.items()])  #126 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conninfo)  #124 (line in Coconut source)


def _quoted(value: str) -> str:  #137 (line in Coconut source)
    return ("'" + value.replace("\\", "\\\\").replace("'", "\\'") + "'")  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #137 (line in Coconut source)


__all__ = [  #142 (line in Coconut source)
    "Settings",  #143 (line in Coconut source)
    "noPreparedStatements",  #144 (line in Coconut source)
    "host",  #145 (line in Coconut source)
    "hostAndPort",  #146 (line in Coconut source)
    "user",  #147 (line in Coconut source)
    "password",  #148 (line in Coconut source)
    "dbname",  #149 (line in Coconut source)
    "applicationName",  #150 (line in Coconut source)
    "other",  #151 (line in Coconut source)
    "connectionString"]  #152 (line in Coconut source)
