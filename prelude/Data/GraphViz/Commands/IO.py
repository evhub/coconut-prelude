#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8341fd05

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/GraphViz/Commands/IO.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Commands.IO: reading and writing Dot code, always in UTF-8, and
running programs that take it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #11 (line in Coconut source)
from prelude.Control.Exception import bracket  #12 (line in Coconut source)
from prelude.Control.Exception import catch  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Data.ByteString import hGetContents  #13 (line in Coconut source)
from prelude.Data.ByteString import hPutStr  #13 (line in Coconut source)
from prelude.Data.GraphViz.Exception import GVProgramExc  #14 (line in Coconut source)
from prelude.Data.GraphViz.Exception import NotUTF8Dot  #14 (line in Coconut source)
from prelude.Data.GraphViz.Printing import renderDotCompact  #15 (line in Coconut source)
from prelude.Data.GraphViz.Printing import toDot  #15 (line in Coconut source)
from prelude.Data.GraphViz.Types import DotRepr  #16 (line in Coconut source)
from prelude.Data.GraphViz.Types import parseDotGraph  #16 (line in Coconut source)
from prelude.Data.GraphViz.Types import printDotGraph  #16 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #17 (line in Coconut source)
from prelude.System.IO import ReadMode  #18 (line in Coconut source)
from prelude.System.IO import WriteMode  #18 (line in Coconut source)
from prelude.System.IO import hClose  #18 (line in Coconut source)
from prelude.System.IO import stdin  #18 (line in Coconut source)
from prelude.System.IO import stdout  #18 (line in Coconut source)
from prelude.System.IO import withFile  #18 (line in Coconut source)
from prelude.System.IO.Temp import withSystemTempFile  #26 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #27 (line in Coconut source)
from prelude.System.Process import cleanupProcess  #27 (line in Coconut source)
from prelude.System.Process import runInteractiveProcess  #27 (line in Coconut source)
from prelude.System.Process import waitForProcess  #27 (line in Coconut source)
from prelude.typevars import TypeForm  #33 (line in Coconut source)


def toUTF8(s: bytes) -> str:  #36 (line in Coconut source)
    """
    toUTF8 :: ByteString -> Text
    -- raises NotUTF8Dot if it's in another encoding
    """  #40 (line in Coconut source)
    try:  #41 (line in Coconut source)
        return s.decode()  #42 (line in Coconut source)
    except UnicodeDecodeError as err:  #43 (line in Coconut source)
        raise NotUTF8Dot(str(err)) from err  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUTF8)  #36 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def hPutDot(handle: T.Any, graph: DotRepr[T.Any]) -> IO[Unit]:  #47 (line in Coconut source)
    """
    hPutDot :: PrintDotRepr dg n => Handle -> dg n -> IO ()
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, f"{printDotGraph(graph)}\n".encode())  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutDot)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def hPutCompactDot(handle: T.Any, graph: DotRepr[T.Any]) -> IO[Unit]:  #54 (line in Coconut source)
    """
    hPutCompactDot :: PrintDotRepr dg n => Handle -> dg n -> IO ()
    -- in one line for each statement, for programs to read
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(handle, f"{renderDotCompact(toDot(graph))}\n".encode())  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutCompactDot)  #54 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def hGetStrict(handle: T.Any) -> IO[str]:  #62 (line in Coconut source)
    """
    hGetStrict :: Handle -> IO Text
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(hGetContents(handle).__fmap__)(toUTF8)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetStrict)  #62 (line in Coconut source)


_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def hGetDot(tp: TypeForm[_coconut_typevar_G_0], handle: T.Any) -> IO[_coconut_typevar_G_0]:  #69 (line in Coconut source)
    """
    hGetDot :: ParseDotRepr dg n => Handle -> IO (dg n)
    -- takes the type of graph first, as parseDotGraph does
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(hGetStrict(handle).__fmap__)(_coconut_partial(parseDotGraph, tp))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetDot)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def writeDotFile(path: str, graph: DotRepr[T.Any]) -> IO[Unit]:  #77 (line in Coconut source)
    """
    writeDotFile :: PrintDotRepr dg n => FilePath -> dg n -> IO ()
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, WriteMode(), _coconut_complex_partial(hPutDot, {1: graph}, 2, ()))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDotFile)  #77 (line in Coconut source)


_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def readDotFile(tp: TypeForm[_coconut_typevar_G_1], path: str) -> IO[_coconut_typevar_G_1]:  #84 (line in Coconut source)
    """
    readDotFile :: ParseDotRepr dg n => FilePath -> IO (dg n)
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, ReadMode(), _coconut_partial(hGetDot, tp))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDotFile)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def putDot(graph: DotRepr[T.Any]) -> IO[Unit]:  #91 (line in Coconut source)
    """
    putDot :: PrintDotRepr dg n => dg n -> IO ()
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(hPutDot)(stdout, graph)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDot)  #91 (line in Coconut source)


_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def readDot(tp: TypeForm[_coconut_typevar_G_2]) -> IO[_coconut_typevar_G_2]:  #98 (line in Coconut source)
    """
    readDot :: ParseDotRepr dg n => IO (dg n)
    -- from the standard input
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(hGetDot)(tp, stdin)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readDot)  #98 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def runCommand(  #106 (line in Coconut source)
    cmd: str,  #107 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #108 (line in Coconut source)
    output: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_A_0]],  #109 (line in Coconut source)
    graph: DotRepr[T.Any]  #110 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #111 (line in Coconut source)
    """
    runCommand :: PrintDotRepr dg n => String -> [String] -> (Handle -> IO a) -> dg n -> IO a
    -- runs a program with a file of Dot code after its arguments, and gives
    --  its output to a function. Raises GVProgramExc if it fails
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(withSystemTempFile)(  #117 (line in Coconut source)
        "graphviz.gv", lambda path, handle: _run(cmd, [*args, path], output, graph, handle))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runCommand)  #106 (line in Coconut source)


@do  #122 (line in Coconut source)
@_coconut_lazy_annotated  #123 (line in Coconut source)
async def _run(  #123 (line in Coconut source)
    cmd: str,  #124 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #125 (line in Coconut source)
    output: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #126 (line in Coconut source)
    graph: DotRepr[T.Any],  #127 (line in Coconut source)
    handle: T.Any  #128 (line in Coconut source)
    ) -> IO[T.Any]:  #129 (line in Coconut source)
    await hPutCompactDot(handle, graph)  #130 (line in Coconut source)
    await hClose(handle)  #131 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def _coconut_lambda_0(err: OSError):  #135 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(_not_runnable(cmd, args, err))  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #132 (line in Coconut source)
            lambda: {"OSError": lambda: OSError})  #135 (line in Coconut source)



    return bracket(  #132 (line in Coconut source)
        catch(  #133 (line in Coconut source)
            runInteractiveProcess(cmd, args, Nothing(), Nothing()),  #134 (line in Coconut source)
            (_coconut_lambda_0)),  #135 (line in Coconut source)
        _clean_up,  #137 (line in Coconut source)
        lambda started: _outcome(cmd, output, *started))  #138 (line in Coconut source)



@_coconut_tco  #142 (line in Coconut source)
def _clean_up(started: T.Any) -> IO[T.Any]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(cleanupProcess((Nothing(), Nothing(), Nothing(), started[3])).__bind__)(  #143 (line in Coconut source)
        lambda _: hClose(started[1]).__bind__(lambda _: hClose(started[2])))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clean_up)  #142 (line in Coconut source)


@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def _outcome(  #149 (line in Coconut source)
    cmd: str,  #150 (line in Coconut source)
    output: _coconut.typing.Callable[[T.Any], IO[T.Any]],  #151 (line in Coconut source)
    inp: T.Any,  #152 (line in Coconut source)
    outp: T.Any,  #153 (line in Coconut source)
    errp: T.Any,  #154 (line in Coconut source)
    process: ProcessHandle  #155 (line in Coconut source)
    ) -> IO[T.Any]:  #156 (line in Coconut source)
    await hClose(inp)  #157 (line in Coconut source)
    result, errors = await concurrently(output(outp), hGetContents(errp))  #158 (line in Coconut source)
    code = await waitForProcess(process)  #159 (line in Coconut source)
    if code == ExitSuccess():  #160 (line in Coconut source)
        return IO.__pure__(result)  #161 (line in Coconut source)
    return throwIO(  #162 (line in Coconut source)
        GVProgramExc(f"Error messages from {cmd}:\n{errors.decode(errors='replace')}"))  #163 (line in Coconut source)



@_coconut_tco  #167 (line in Coconut source)
def _not_runnable(cmd: str, args: _coconut.typing.Sequence[str], err: OSError) -> GVProgramExc:  #167 (line in Coconut source)
    return _coconut_tail_call_of(GVProgramExc)(  #168 (line in Coconut source)
        f"Unable to call the command {cmd} with the arguments: \"{' '.join(args)}\" because of: {err}")  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_runnable)  #167 (line in Coconut source)


__all__ = [  #173 (line in Coconut source)
    "toUTF8",  #174 (line in Coconut source)
    "hPutDot",  #175 (line in Coconut source)
    "hPutCompactDot",  #176 (line in Coconut source)
    "hGetStrict",  #177 (line in Coconut source)
    "hGetDot",  #178 (line in Coconut source)
    "writeDotFile",  #179 (line in Coconut source)
    "readDotFile",  #180 (line in Coconut source)
    "putDot",  #181 (line in Coconut source)
    "readDot",  #182 (line in Coconut source)
    "runCommand"]  #183 (line in Coconut source)
