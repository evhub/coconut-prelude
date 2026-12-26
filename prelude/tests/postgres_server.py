#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84539b3d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/postgres_server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""A PostgreSQL server that's started for tests, if there's one installed."""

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



import glob  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import shutil  #5 (line in Coconut source)
import socket  #6 (line in Coconut source)
import subprocess  #7 (line in Coconut source)
import tempfile  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)


_FOUND = sorted(glob.glob("/usr/lib/postgresql/*/bin/initdb"))  #14 (line in Coconut source)

#: the folder that has initdb and pg_ctl
BINARIES: _coconut.typing.Optional[str] = (  #17 (line in Coconut source)
    os.path.dirname((_FOUND[-1] if (__coconut_none_coalesce_0__ := shutil.which("initdb")) is None else __coconut_none_coalesce_0__))  #18 (line in Coconut source)
    if _FOUND or shutil.which("initdb")  #19 (line in Coconut source)
    else None)  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)

#: (the server refuses to run as root)
_AS_ROOT = os.name == "posix" and os.getuid() == 0  #24 (line in Coconut source)

can_run = BINARIES is not None and (not _AS_ROOT or shutil.which("runuser") is not None)  #26 (line in Coconut source)

needs_postgres = pytest.mark.skipif(not can_run, reason="there's no PostgreSQL server")  #28 (line in Coconut source)

_LOGINS = """
local   all all               trust
host    all scram   127.0.0.1/32 scram-sha-256
host    all md5     127.0.0.1/32 md5
host    all plain   127.0.0.1/32 password
hostssl all secure  127.0.0.1/32 scram-sha-256
host    all nobody  127.0.0.1/32 reject
host    all postgres 127.0.0.1/32 trust
"""  #38 (line in Coconut source)


def _free_port() -> int:  #41 (line in Coconut source)
    with socket.socket() as sock:  #42 (line in Coconut source)
        sock.bind(("127.0.0.1", 0))  #43 (line in Coconut source)
        return sock.getsockname()[1]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_free_port)  #41 (line in Coconut source)


class PostgresServer():  #47 (line in Coconut source)
    """
    A server while a with block runs, on a socket in its folder and on a port
    of 127.0.0.1, with a user for each way to log in.
    """  #51 (line in Coconut source)

    def __init__(self) -> None:  #53 (line in Coconut source)
        # (which another user has to be able to get into)
        self.folder = tempfile.mkdtemp(prefix="pg", dir="/tmp")  # NOQA (which server this is)  #55 (line in Coconut source)
        self.port = _free_port()  # NOQA (which server this is)  #56 (line in Coconut source)
        self.connstr = f"host={self.folder} port={self.port} user=postgres"  # NOQA (which server this is)  #57 (line in Coconut source)


    def _run(self, *args: str) -> None:  #59 (line in Coconut source)
        subprocess.run(  #60 (line in Coconut source)
            [*(["runuser", "-u", "postgres", "--"] if _AS_ROOT else []), *args],  #61 (line in Coconut source)
            check=True, stdout=subprocess.DEVNULL, cwd="/")  #62 (line in Coconut source)


    def __enter__(self) -> T.Any:  #65 (line in Coconut source)
        (data, binaries) = (f"{self.folder}/data", ("" if BINARIES is None else BINARIES))  #66 (line in Coconut source)
        if _AS_ROOT:  #67 (line in Coconut source)
            shutil.chown(self.folder, "postgres")  #68 (line in Coconut source)
        self._run(  #69 (line in Coconut source)
            f"{binaries}/initdb",  #70 (line in Coconut source)
            "-D",  #71 (line in Coconut source)
            data,  #72 (line in Coconut source)
            "-U",  #73 (line in Coconut source)
            "postgres",  #74 (line in Coconut source)
            "--auth=trust",  #75 (line in Coconut source)
            "--no-sync",  #76 (line in Coconut source)
            "--encoding=UTF8", "--locale=C")  #77 (line in Coconut source)
        self._run(  #79 (line in Coconut source)
            "openssl",  #80 (line in Coconut source)
            "req",  #81 (line in Coconut source)
            "-x509",  #82 (line in Coconut source)
            "-newkey",  #83 (line in Coconut source)
            "rsa:2048",  #84 (line in Coconut source)
            "-nodes",  #85 (line in Coconut source)
            "-days",  #86 (line in Coconut source)
            "2",  #87 (line in Coconut source)
            "-subj",  #88 (line in Coconut source)
            "/CN=localhost",  #89 (line in Coconut source)
            "-addext", "subjectAltName=DNS:localhost", "-keyout", f"{data}/server.key",  #90 (line in Coconut source)
            "-out", f"{data}/server.crt")  #91 (line in Coconut source)
        with open(f"{data}/pg_hba.conf", "w") as logins:  #93 (line in Coconut source)
            logins.write(_LOGINS)  #94 (line in Coconut source)
        self._run(  #95 (line in Coconut source)
            f"{binaries}/pg_ctl", "-D", data, "-w", "-l", f"{self.folder}/log", "-o",  #96 (line in Coconut source)
            f"-p {self.port} -k {self.folder} -c listen_addresses=127.0.0.1 -c fsync=off -c ssl=on",  #97 (line in Coconut source)
            "start")  #98 (line in Coconut source)
        shutil.copy(f"{data}/server.crt", f"{self.folder}/root.crt")  #100 (line in Coconut source)
        return self  #101 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #103 (line in Coconut source)
        self._run(  #104 (line in Coconut source)
            f"{BINARIES}/pg_ctl", "-D", f"{self.folder}/data", "-m", "immediate", "stop")  #105 (line in Coconut source)
        shutil.rmtree(self.folder, ignore_errors=True)  #107 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #107 (line in Coconut source)
