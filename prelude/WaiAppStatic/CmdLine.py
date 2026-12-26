#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28f0269e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/WaiAppStatic/CmdLine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
WaiAppStatic.CmdLine (the wai-app-static package): a command that serves a
folder.

    python -m prelude.WaiAppStatic.CmdLine --docroot public --port 8000
"""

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



import os as _os  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Control.Monad import unless  #13 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #14 (line in Coconut source)
from prelude.Network.Mime import defaultMimeMap  #15 (line in Coconut source)
from prelude.Network.Mime import defaultMimeType  #15 (line in Coconut source)
from prelude.Network.Mime import mimeByExt  #15 (line in Coconut source)
from prelude.Network.Wai import Application  #16 (line in Coconut source)
from prelude.Network.Wai import Middleware  #16 (line in Coconut source)
from prelude.Network.Wai.Application.Static import defaultFileServerSettings  #17 (line in Coconut source)
from prelude.Network.Wai.Application.Static import staticApp  #17 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #18 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettings  #18 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setHost  #18 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #18 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #24 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import gzip  #24 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCompress  #24 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import logStdout  #25 (line in Coconut source)
from prelude.Options.Applicative import abortOption  #26 (line in Coconut source)
from prelude.Options.Applicative import auto  #26 (line in Coconut source)
from prelude.Options.Applicative import execParser  #26 (line in Coconut source)
from prelude.Options.Applicative import fullDesc  #26 (line in Coconut source)
from prelude.Options.Applicative import help  #26 (line in Coconut source)
from prelude.Options.Applicative import hidden  #26 (line in Coconut source)
from prelude.Options.Applicative import info  #26 (line in Coconut source)
from prelude.Options.Applicative import long  #26 (line in Coconut source)
from prelude.Options.Applicative import many  #26 (line in Coconut source)
from prelude.Options.Applicative import maybeReader  #26 (line in Coconut source)
from prelude.Options.Applicative import metavar  #26 (line in Coconut source)
from prelude.Options.Applicative import option  #26 (line in Coconut source)
from prelude.Options.Applicative import Parser  #26 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #26 (line in Coconut source)
from prelude.Options.Applicative import short  #26 (line in Coconut source)
from prelude.Options.Applicative import showDefault  #26 (line in Coconut source)
from prelude.Options.Applicative import ShowHelpText  #26 (line in Coconut source)
from prelude.Options.Applicative import strOption  #26 (line in Coconut source)
from prelude.Options.Applicative import switch  #26 (line in Coconut source)
from prelude.Options.Applicative import value  #26 (line in Coconut source)
from prelude.util import curried  #42 (line in Coconut source)
from prelude.WaiAppStatic.Types import toPiece  #43 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #44 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #44 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #44 (line in Coconut source)


class Args(_coconut.NamedTuple("Args", [("docroot", 'str'), ("index", '_coconut.typing.Sequence[str]'), ("port", 'int'), ("noindex", 'bool'), ("quiet", 'bool'), ("verbose", 'bool'), ("mime", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]'), ("host", 'str')])):  #47 (line in Coconut source)
    """
    data Args = Args {docroot :: FilePath, index :: [FilePath], port :: Int, noindex :: Bool, quiet :: Bool, verbose :: Bool, mime :: [(String, String)], host :: String}
    """  #59 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('docroot', 'index', 'port', 'noindex', 'quiet', 'verbose', 'mime', 'host')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        docroot: str  #47 (line in Coconut source)
        index: _coconut.typing.Sequence[str]  #47 (line in Coconut source)
        port: int  #47 (line in Coconut source)
        noindex: bool  #47 (line in Coconut source)
        quiet: bool  #47 (line in Coconut source)
        verbose: bool  #47 (line in Coconut source)
        mime: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #47 (line in Coconut source)
        host: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (docroot, index, port, noindex, quiet, verbose, mime, host,) = _coconut.data_field_getters(8)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('docroot', 'index', 'port', 'noindex', 'quiet', 'verbose', 'mime', 'host'))  #47 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def _shown(name: str, what: str):  #62 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3e))((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long(name), short(name[0])), metavar(name.upper())), help(what))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _coconut_where__mime_pair_0(given: str) -> Maybe[(_coconut.typing.Tuple[str, str])]:  #100 (line in Coconut source)
    extension, equals, mime_type = given.partition("=")  #101 (line in Coconut source)
    if equals:  #102 (line in Coconut source)
        return _coconut_tail_call_of(Just)((extension, mime_type))  #102 (line in Coconut source)
    return nothing  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__mime_pair_0)  #100 (line in Coconut source)


_args: Parser = ((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #67 (line in Coconut source)
    curried(Args),  #68 (line in Coconut source)
    strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(_shown("docroot", "The folder to serve"), value(".")), showDefault))),  #69 (line in Coconut source)
    many(  #70 (line in Coconut source)
        strOption(  #71 (line in Coconut source)
            _shown(  #72 (line in Coconut source)
                "index",  #73 (line in Coconut source)
                "The name of a file to show for its folder (index.html and index.htm by default)")))),  #74 (line in Coconut source)
    option(  #78 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(_shown("port", "The port to listen on"), value(3000)), showDefault))),  #79 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #81 (line in Coconut source)
        long("noindex"),  #82 (line in Coconut source)
        short("n")),  #83 (line in Coconut source)
        help("List what's in every folder, even if it has an index")))),  #84 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("quiet"), short("q")), help("Don't say what's being served")))),  #86 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("verbose"), short("v")), help("Log requests")))),  #87 (line in Coconut source)
    many(  #88 (line in Coconut source)
        option(  #89 (line in Coconut source)
            maybeReader(_coconut_where__mime_pair_0),  #90 (line in Coconut source)
            _shown("mime", "Another type of file, such as wat=text/plain")))),  #91 (line in Coconut source)
    strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #94 (line in Coconut source)
        _shown("host", "What to listen on: an address, or * for all of them"),  #95 (line in Coconut source)
        value("*")),  #96 (line in Coconut source)
        showDefault))))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

@_coconut_tco  #105 (line in Coconut source)
def appOf(args: Args) -> Application:  #105 (line in Coconut source)
    """The application for a command's arguments, without any middleware."""  #106 (line in Coconut source)
    _coconut_where_types_0 = {  #115 (line in Coconut source)
        **defaultMimeMap,  #116 (line in Coconut source)
        **{extension: mime_type.encode() for extension, mime_type in args.mime}}  #117 (line in Coconut source)


    return _coconut_tail_call_of(staticApp)(defaultFileServerSettings(args.docroot)._replace(  #107 (line in Coconut source)
        ssIndices=[] if args.noindex else catMaybes(  #108 (line in Coconut source)
            map(toPiece, args.index or ["index.html", "index.htm"])),  #109 (line in Coconut source)
        ssGetMimeType=lambda file: IO(  #111 (line in Coconut source)
            lambda: mimeByExt(_coconut_where_types_0, defaultMimeType, file.fileName.name))))  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(appOf)  #105 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def runCommandLine(middleware: _coconut.typing.Callable[[Args], Middleware]) -> IO[Unit]:  #121 (line in Coconut source)
    """
    runCommandLine :: (Args -> Middleware) -> IO ()
    -- the command, with something more
    """  #125 (line in Coconut source)
    # (-h is --host)
    _coconut_where_help_option_0 = abortOption(  #131 (line in Coconut source)
        ShowHelpText(nothing), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("help"), help("Show this help text")), hidden))  #132 (line in Coconut source)

    @_coconut_tco  #135 (line in Coconut source)
    def _coconut_where_serve_0(args: Args) -> IO[Unit]:  #135 (line in Coconut source)
        indices = (  #136 (line in Coconut source)
            "no"  #137 (line in Coconut source)
            if args.noindex  #138 (line in Coconut source)
            else str([*args.index,] or ["index.html", "index.htm"]))  #139 (line in Coconut source)
        says = f"Serving directory {_os.path.realpath(args.docroot)} on port {args.port} with {indices} index files."  #141 (line in Coconut source)
        app = (  #142 (line in Coconut source)
            (gzip(defaultGzipSettings._replace(gzipFiles=GzipCompress())))(  #146 (line in Coconut source)
            ((logStdout if args.verbose else ident))(  #145 (line in Coconut source)
            (middleware(args))(  #144 (line in Coconut source)
            appOf(args)))))  #143 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(unless(args.quiet, putStrLn(says)), runSettings(  #148 (line in Coconut source)
            (setHost)(args.host, (setPort)(args.port, defaultSettings)), app))  #149 (line in Coconut source)


    #: main :: IO ()
    #: -- the warp-static program
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_serve_0, None, lambda: {"Args": lambda: Args, "IO": lambda: IO, "Unit": lambda: Unit})  #135 (line in Coconut source)


    return _coconut_tail_call_of((bind))(  #126 (line in Coconut source)
        execParser(info((_coconut_op_U3c_U2a_U3e)(_coconut_where_help_option_0, _args), (_coconut_op_U3c_U3e)(fullDesc, progDesc("Serve a folder")))), _coconut_where_serve_0)  #127 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommandLine)  #121 (line in Coconut source)


main: IO[Unit] = runCommandLine(const(ident))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)


if __name__ == "__main__":  #158 (line in Coconut source)
    unsafePerformIO(main)  #159 (line in Coconut source)


__all__ = ["runCommandLine", "Args", "main"]  #162 (line in Coconut source)
