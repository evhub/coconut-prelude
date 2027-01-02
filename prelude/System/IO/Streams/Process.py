#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7956bd87

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/IO/Streams/Process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Process (the io-streams package): what goes into and comes out
of a process, as streams. (prelude.System.Process has what to do with the
ProcessHandle.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.System.IO import hClose  #11 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import atEndOfInput  #12 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import atEndOfOutput  #12 (line in Coconut source)
from prelude.System.IO.Streams.Handle import handleToInputStream  #13 (line in Coconut source)
from prelude.System.IO.Streams.Handle import handleToOutputStream  #13 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import lockingInputStream  #14 (line in Coconut source)
from prelude.System.IO.Streams.Internal import lockingOutputStream  #14 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #20 (line in Coconut source)
from prelude.System.Process import runInteractiveCommand as _command  #20 (line in Coconut source)
from prelude.System.Process import runInteractiveProcess as _process  #20 (line in Coconut source)


#: The process's input, output, and error output.
if TYPE_CHECKING:  #28 (line in Coconut source)
    _Streams = _coconut.TypeAliasType("_Streams", '(_coconut.typing.Tuple[OutputStream[bytes], InputStream[bytes], InputStream[bytes], ProcessHandle])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _Streams = _coconut_type_alias('_Streams', '(_coconut.typing.Tuple[OutputStream[bytes], InputStream[bytes], InputStream[bytes], ProcessHandle])', _coconut.globals())  #28 (line in Coconut source)



@_coconut_tco  #33 (line in Coconut source)
def runInteractiveCommand(command: str) -> IO[_Streams]:  #33 (line in Coconut source)
    """
    runInteractiveCommand
        :: String
        -> IO (OutputStream ByteString, InputStream ByteString, InputStream ByteString, ProcessHandle)
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(_command(command).__bind__)(_as_streams)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveCommand)  #33 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def runInteractiveProcess(  #42 (line in Coconut source)
    executable: str,  #43 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #44 (line in Coconut source)
    cwd: Maybe[str],  #45 (line in Coconut source)
    env: Maybe[T.Any]  #46 (line in Coconut source)
    ) -> IO[_Streams]:  #47 (line in Coconut source)
    """
    runInteractiveProcess
        :: FilePath -> [String] -> Maybe FilePath -> Maybe [(String, String)]
        -> IO (OutputStream ByteString, InputStream ByteString, InputStream ByteString, ProcessHandle)
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(_process(executable, args, cwd, env).__bind__)(_as_streams)  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInteractiveProcess)  #42 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _as_streams(handles: (_coconut.typing.Tuple[T.Any, T.Any, T.Any, ProcessHandle])) -> IO[_Streams]:  #56 (line in Coconut source)
    """Each handle as a stream, whose end closes it."""  #57 (line in Coconut source)
    into, out, err, process = handles  #58 (line in Coconut source)

    @_coconut_tco  #60 (line in Coconut source)
    def reading(handle: T.Any) -> IO[InputStream[bytes]]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(handleToInputStream(handle)  #61 (line in Coconut source)
            .__bind__(_coconut_partial(atEndOfInput, hClose(handle)))  #62 (line in Coconut source)
            .__bind__)(lockingInputStream)  #63 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reading, None, lambda: {"T": lambda: T, "IO": lambda: IO, "InputStream": lambda: InputStream, "bytes": lambda: bytes})  #60 (line in Coconut source)


    return _coconut_tail_call_of(handleToOutputStream(into)  #66 (line in Coconut source)
        .__bind__(_coconut_partial(atEndOfOutput, hClose(into)))  #68 (line in Coconut source)
        .__bind__(lockingOutputStream)  #69 (line in Coconut source)
        .__bind__)(lambda stdin: reading(out).__bind__(  #70 (line in Coconut source)
            lambda stdout: reading(err).__fmap__(lambda stderr: (stdin, stdout, stderr, process))))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_streams)  #56 (line in Coconut source)


__all__ = ["runInteractiveCommand", "runInteractiveProcess"]  #76 (line in Coconut source)
