#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x227203e1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/LibPQ/Conninfo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.LibPQ.Conninfo: connection strings, such as
"host=localhost dbname=app" or "postgresql://user@localhost/app", with what
they leave out from the environment ($PGHOST, …) and ~/.pgpass.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import getpass as _getpass  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import re as _re  #9 (line in Coconut source)
import ssl as _ssl  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from urllib.parse import parse_qsl as _parse_qsl  #12 (line in Coconut source)
from urllib.parse import unquote as _unquote  #12 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    Options = _coconut.TypeAliasType("Options", 'T.Mapping[str, str]')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Options = _coconut_type_alias('Options', 'T.Mapping[str, str]', _coconut.globals())  #15 (line in Coconut source)


#: the environment's variable for each option that has one
_VARIABLES = frozendict({  #18 (line in Coconut source)
    "host": "PGHOST",  #19 (line in Coconut source)
    "hostaddr": "PGHOSTADDR",  #20 (line in Coconut source)
    "port": "PGPORT",  #21 (line in Coconut source)
    "dbname": "PGDATABASE",  #22 (line in Coconut source)
    "user": "PGUSER",  #23 (line in Coconut source)
    "password": "PGPASSWORD",  #24 (line in Coconut source)
    "passfile": "PGPASSFILE",  #25 (line in Coconut source)
    "options": "PGOPTIONS",  #26 (line in Coconut source)
    "application_name": "PGAPPNAME",  #27 (line in Coconut source)
    "sslmode": "PGSSLMODE",  #28 (line in Coconut source)
    "sslcert": "PGSSLCERT",  #29 (line in Coconut source)
    "sslkey": "PGSSLKEY",  #30 (line in Coconut source)
    "sslrootcert": "PGSSLROOTCERT",  #31 (line in Coconut source)
    "connect_timeout": "PGCONNECT_TIMEOUT",  #32 (line in Coconut source)
    "client_encoding": "PGCLIENTENCODING"})  #33 (line in Coconut source)

_DEFAULTS = frozendict(port="5432", sslmode="prefer", client_encoding="UTF8")  #36 (line in Coconut source)

#: options of the original's that make no difference here
_IGNORED = frozenset([  #39 (line in Coconut source)
    "keepalives", "keepalives_idle", "keepalives_interval", "keepalives_count",  #40 (line in Coconut source)
    "tcp_user_timeout", "fallback_application_name", "sslcompression", "sslsni",  #41 (line in Coconut source)
    "gssencmode", "krbsrvname", "gsslib", "channel_binding"])  #42 (line in Coconut source)

_MODES = ("disable", "allow", "prefer", "require", "verify-ca", "verify-full")  #45 (line in Coconut source)

_SETTING = _re.compile(  #47 (line in Coconut source)
    r"\s*(\w+)\s*=\s*('(?:[^'\\]|\\.)*'|(?:[^\s'\\]|\\.)*)(?=\s|\Z)\s*", _re.DOTALL)  #48 (line in Coconut source)

_URI = _re.compile(  #51 (line in Coconut source)
    r"postgres(?:ql)?://(?:(?P<user>[^:@/?]*)(?::(?P<password>[^@/?]*))?@)?"  #52 (line in Coconut source)
    + r"(?P<hosts>[^/?]*)(?:/(?P<dbname>[^?]*))?(?:\?(?P<rest>.*))?")  #53 (line in Coconut source)


class ConninfoError(ValueError):  #57 (line in Coconut source)
    """A connection string that isn't one."""  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _unescaped(value: str) -> str:  #61 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)(r"\\(.)", r"\1", value[1:-1] if value.startswith("'") else value)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped)  #61 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _settings(text: str) -> Options:  #65 (line in Coconut source)
    """The options in "host=localhost dbname='my app'"."""  #66 (line in Coconut source)
    found = [*_SETTING.finditer(text),]  #67 (line in Coconut source)
    if sum((len(setting[0]) for setting in found)) != len(text.strip()) and "".join(  #68 (line in Coconut source)
        (setting[0] for setting in found)  #69 (line in Coconut source)
        ).strip() != text.strip():  #70 (line in Coconut source)
        raise ConninfoError(  #71 (line in Coconut source)
            f"a connection string has to be made of name=value: {_hidden(text)!r}")  #72 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({setting[1]: _unescaped(setting[2]) for setting in found})  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settings)  #65 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _hidden(text: str) -> str:  #77 (line in Coconut source)
    """A connection string without its password, to show in an error."""  #78 (line in Coconut source)
    return _coconut_tail_call_of(((_coconut_complex_partial(_re.sub, {0: r"(://[^:@/?]*:)[^@/?]*@", 1: r"\1***@"}, 3, ()))))((_re.sub)(r"(password\s*=\s*)('(?:[^'\\]|\\.)*'|\S*)", r"\1***", text))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hidden)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    def _host_and_port(spec: str) -> (_coconut.typing.Tuple[str, str]):  #84 (line in Coconut source)

        if spec.startswith("["):  #87 (line in Coconut source)
            _coconut_where_address_0, _coconut_where___0, _coconut_where_port_0 = spec.partition("]")  #88 (line in Coconut source)
            return (_coconut_where_address_0[1:], _coconut_where_port_0[1:])  #87 (line in Coconut source)

        _coconut_where_host_0, _coconut_where___1, _coconut_where_port_1 = spec.partition(":")  #90 (line in Coconut source)


        return (_unquote(_coconut_where_host_0), _coconut_where_port_1)  #89 (line in Coconut source)

else:  #84 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'str', "return": '(_coconut.typing.Tuple[str, str])'})  #84 (line in Coconut source)
    def _host_and_port(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        # (an IPv6 address is in brackets)
        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #87 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_0  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #87 (line in Coconut source)
                if spec.startswith("["):  #87 (line in Coconut source)

                    _coconut_where_address_0, _coconut_where___0, _coconut_where_port_0 = spec.partition("]")  #88 (line in Coconut source)
                    return (_coconut_where_address_0[1:], _coconut_where_port_0[1:])  #87 (line in Coconut source)

                else:  #87 (line in Coconut source)
                    _coconut_match_check_0 = False  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #89 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_1  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #89 (line in Coconut source)

                _coconut_where_host_0, _coconut_where___1, _coconut_where_port_1 = spec.partition(":")  #90 (line in Coconut source)


                return (_unquote(_coconut_where_host_0), _coconut_where_port_1)  #89 (line in Coconut source)


        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _host_and_port', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




@_coconut_tco  #93 (line in Coconut source)
def _from_uri(text: str) -> Options:  #93 (line in Coconut source)
    match_ = _URI.fullmatch(text)  #94 (line in Coconut source)
    if match_ is None:  #95 (line in Coconut source)
        raise ConninfoError(f"not a connection URI: {_hidden(text)!r}")  #96 (line in Coconut source)
    hosts = [*map(_host_and_port, match_["hosts"].split(",")),]  #97 (line in Coconut source)
    ports = ",".join((port for _, port in hosts))  #98 (line in Coconut source)
    found = {  #99 (line in Coconut source)
        "user": _unquote(("" if (__coconut_none_coalesce_0__ := match_["user"]) is None else __coconut_none_coalesce_0__)),  #100 (line in Coconut source)
        "password": _unquote(("" if (__coconut_none_coalesce_1__ := match_["password"]) is None else __coconut_none_coalesce_1__)),  #101 (line in Coconut source)
        "host": ",".join((host for host, _ in hosts)),  #102 (line in Coconut source)
        "port": ports if ports.strip(",") else "",  #103 (line in Coconut source)
        "dbname": _unquote(("" if (__coconut_none_coalesce_2__ := match_["dbname"]) is None else __coconut_none_coalesce_2__)),  #104 (line in Coconut source)
        **dict(_parse_qsl(("" if (__coconut_none_coalesce_3__ := match_["rest"]) is None else __coconut_none_coalesce_3__), keep_blank_values=True))}  #105 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({  #107 (line in Coconut source)
        # (JDBC's way of asking for TLS)
        "sslmode" if name == "ssl" else name: "require" if name == "ssl" else value  #109 (line in Coconut source)
        for name, value in found.items() if value})  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_uri)  #93 (line in Coconut source)


def parse_conninfo(text: str) -> Options:  #114 (line in Coconut source)
    """The options that a connection string gives itself."""  #115 (line in Coconut source)
    given = (  #116 (line in Coconut source)
        _from_uri(text)  #117 (line in Coconut source)
        if text.startswith(("postgres://", "postgresql://"))  #118 (line in Coconut source)
        else _settings(text))  #119 (line in Coconut source)
    unknown = given.keys() - _VARIABLES.keys() - _IGNORED  #121 (line in Coconut source)
    if unknown:  #122 (line in Coconut source)
        raise ConninfoError(f"invalid connection option {min(unknown)!r}")  #123 (line in Coconut source)
    if given.get("sslmode", "prefer") not in _MODES:  #124 (line in Coconut source)
        raise ConninfoError(f"invalid sslmode value: {given['sslmode']!r}")  #125 (line in Coconut source)
    return given  #126 (line in Coconut source)


# (each field of a line of ~/.pgpass, where \: and \\ are escaped)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse_conninfo)  #114 (line in Coconut source)


_FIELD = _re.compile(r"((?:[^\\:]|\\.)*)(?::|\Z)")  #130 (line in Coconut source)


def _pgpass_lines(path: str) -> T.List[T.List[str]]:  #133 (line in Coconut source)
    try:  #134 (line in Coconut source)
        # (which the original ignores too if others can read it)
        if _os.name == "posix" and _os.stat(path).st_mode & 0o077:  #136 (line in Coconut source)
            return []  #137 (line in Coconut source)
        with open(path, encoding="utf-8") as file:  #138 (line in Coconut source)
            return [  #139 (line in Coconut source)
                [_unescaped(field) for field in _FIELD.findall(line.rstrip("\r\n"))][:5]  #140 (line in Coconut source)
                for line in file if line.strip() and not line.startswith("#")]  #141 (line in Coconut source)
    except (OSError, UnicodeDecodeError):  #143 (line in Coconut source)
        return []  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pgpass_lines)  #133 (line in Coconut source)


def saved_password(options: Options, host: str, port: str) -> _coconut.typing.Optional[str]:  #147 (line in Coconut source)
    """A password from ~/.pgpass, whose lines are host:port:database:user:password."""  #148 (line in Coconut source)
    path = (_os.path.expanduser("~/.pgpass") if (__coconut_none_coalesce_4__ := options.get("passfile")) is None else __coconut_none_coalesce_4__)  #149 (line in Coconut source)
    # (sockets in the usual place are localhost's)
    wanted = [  #151 (line in Coconut source)
        "localhost" if host.startswith("/") else host,  #152 (line in Coconut source)
        port,  #153 (line in Coconut source)
        options["dbname"],  #154 (line in Coconut source)
        options["user"]]  #155 (line in Coconut source)
    return next((  #157 (line in Coconut source)
        password for *given, password in _pgpass_lines(path)  #158 (line in Coconut source)
        if len(given) == 4 and all((x in ("*", y) for x, y in zip(given, wanted))))  #159 (line in Coconut source)
        , None)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(saved_password)  #147 (line in Coconut source)


def _current_user() -> str:  #163 (line in Coconut source)
    try:  #164 (line in Coconut source)
        return _getpass.getuser()  #165 (line in Coconut source)
    except (ImportError, KeyError, OSError):  #166 (line in Coconut source)
        raise ConninfoError("there's no user name: give one with user=…") from None  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_current_user)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def all_options(text: str) -> Options:  #170 (line in Coconut source)
    """A connection string's options, and the environment's, and defaults for the rest."""  #171 (line in Coconut source)
    given = {  #172 (line in Coconut source)
        **_DEFAULTS, **{  #173 (line in Coconut source)
            name: _os.environ[variable] for name, variable in _VARIABLES.items()  #175 (line in Coconut source)
            if _os.environ.get(variable)},  #176 (line in Coconut source)
        **{name: value for name, value in parse_conninfo(text).items() if value}}  #178 (line in Coconut source)
    user = (_current_user() if (__coconut_none_coalesce_5__ := given.get("user")) is None else __coconut_none_coalesce_5__)  #180 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({"dbname": user, **given, "user": user})  #181 (line in Coconut source)


# Where to connect:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all_options)  #170 (line in Coconut source)


def _socket_folder(port: str) -> str:  #187 (line in Coconut source)
    return next((  #187 (line in Coconut source)
            folder for folder in ("/var/run/postgresql", "/tmp")  #189 (line in Coconut source)
            if _os.path.exists(f"{folder}/.s.PGSQL.{port}")),  #190 (line in Coconut source)
        "localhost")  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_socket_folder)  #187 (line in Coconut source)


def addresses(options: Options) -> T.List[(_coconut.typing.Tuple[str, str])]:  #196 (line in Coconut source)
    """The hosts and ports to try, one after the other; a host that starts with / has a socket."""  #197 (line in Coconut source)
    hosts = ((("" if (__coconut_none_coalesce_6__ := options.get("host")) is None else __coconut_none_coalesce_6__) if (__coconut_none_coalesce_7__ := options.get("hostaddr")) is None else __coconut_none_coalesce_7__)).split(",")  #198 (line in Coconut source)
    ports = options["port"].split(",")  #199 (line in Coconut source)
    if len(ports) not in (1, len(hosts)):  #200 (line in Coconut source)
        raise ConninfoError(  #201 (line in Coconut source)
            f"could not match {len(ports)} port numbers to {len(hosts)} hosts")  #202 (line in Coconut source)
    return [  #204 (line in Coconut source)
        (host or _socket_folder(port or "5432"), port or "5432")  #205 (line in Coconut source)
        for host, port in zip(hosts, ports * len(hosts) if len(ports) == 1 else ports)]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addresses)  #196 (line in Coconut source)


def _root_certificate(options: Options) -> _coconut.typing.Optional[str]:  #210 (line in Coconut source)
    _coconut_where_usual_0 = _os.path.expanduser("~/.postgresql/root.crt")  #212 (line in Coconut source)


    return ((_coconut_where_usual_0 if _os.path.exists(_coconut_where_usual_0) else None) if (__coconut_none_coalesce_8__ := options.get("sslrootcert")) is None else __coconut_none_coalesce_8__)  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root_certificate)  #210 (line in Coconut source)


def tls_context(options: Options) -> _ssl.SSLContext:  #215 (line in Coconut source)
    """What sslmode asks for; only the verify- modes (or a root certificate) check who the server is."""  #216 (line in Coconut source)
    mode = options["sslmode"]  #217 (line in Coconut source)
    root = _root_certificate(options)  #218 (line in Coconut source)
    if mode.startswith("verify-") and root is None:  #219 (line in Coconut source)
        raise ConninfoError(  #220 (line in Coconut source)
            f"sslmode={mode} needs a root certificate (or sslrootcert=system)")  #221 (line in Coconut source)
    context = _ssl.create_default_context(  #223 (line in Coconut source)
        cafile=None if root in (None, "system") else root)  #224 (line in Coconut source)
    checked = mode.startswith("verify-") or mode == "require" and root is not None  #226 (line in Coconut source)
    context.check_hostname = mode == "verify-full" or root == "system"  # NOQA (an SSLContext's options)  #227 (line in Coconut source)
    context.verify_mode = _ssl.CERT_REQUIRED if checked else _ssl.CERT_NONE  # NOQA (an SSLContext's options)  #228 (line in Coconut source)
    if options.get("sslcert"):  #229 (line in Coconut source)
        context.load_cert_chain(options["sslcert"], options.get("sslkey"))  #230 (line in Coconut source)
    return context  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tls_context)  #215 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "Options",  #235 (line in Coconut source)
    "ConninfoError",  #236 (line in Coconut source)
    "parse_conninfo",  #237 (line in Coconut source)
    "all_options",  #238 (line in Coconut source)
    "saved_password",  #239 (line in Coconut source)
    "addresses",  #240 (line in Coconut source)
    "tls_context"]  #241 (line in Coconut source)
