#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf77a8d09

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/IO/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.IO.ByteString: System.Posix.IO, reading and writing bytes.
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



import os as _os  #5 (line in Coconut source)

from prelude.base.io import IO  #7 (line in Coconut source)
from prelude.System.Posix.IO import AppendOnWrite  #8 (line in Coconut source)
from prelude.System.Posix.IO import closeFd  #8 (line in Coconut source)
from prelude.System.Posix.IO import CloseOnExec  #8 (line in Coconut source)
from prelude.System.Posix.IO import createFile  #8 (line in Coconut source)
from prelude.System.Posix.IO import createFileAt  #8 (line in Coconut source)
from prelude.System.Posix.IO import createPipe  #8 (line in Coconut source)
from prelude.System.Posix.IO import defaultFileFlags  #8 (line in Coconut source)
from prelude.System.Posix.IO import dup  #8 (line in Coconut source)
from prelude.System.Posix.IO import dupTo  #8 (line in Coconut source)
from prelude.System.Posix.IO import FdOption  #8 (line in Coconut source)
from prelude.System.Posix.IO import fdSeek  #8 (line in Coconut source)
from prelude.System.Posix.IO import fdToHandle  #8 (line in Coconut source)
from prelude.System.Posix.IO import FileLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import getLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import handleToFd  #8 (line in Coconut source)
from prelude.System.Posix.IO import LockRequest  #8 (line in Coconut source)
from prelude.System.Posix.IO import NonBlockingRead  #8 (line in Coconut source)
from prelude.System.Posix.IO import openFd  #8 (line in Coconut source)
from prelude.System.Posix.IO import openFdAt  #8 (line in Coconut source)
from prelude.System.Posix.IO import OpenFileFlags  #8 (line in Coconut source)
from prelude.System.Posix.IO import OpenMode  #8 (line in Coconut source)
from prelude.System.Posix.IO import queryFdOption  #8 (line in Coconut source)
from prelude.System.Posix.IO import ReadLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import ReadOnly  #8 (line in Coconut source)
from prelude.System.Posix.IO import ReadWrite  #8 (line in Coconut source)
from prelude.System.Posix.IO import setFdOption  #8 (line in Coconut source)
from prelude.System.Posix.IO import setLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import stdError  #8 (line in Coconut source)
from prelude.System.Posix.IO import stdInput  #8 (line in Coconut source)
from prelude.System.Posix.IO import stdOutput  #8 (line in Coconut source)
from prelude.System.Posix.IO import SynchronousWrites  #8 (line in Coconut source)
from prelude.System.Posix.IO import Unlock  #8 (line in Coconut source)
from prelude.System.Posix.IO import waitToSetLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import WriteLock  #8 (line in Coconut source)
from prelude.System.Posix.IO import WriteOnly  #8 (line in Coconut source)
from prelude.System.Posix.IO import _read  #45 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def fdRead(fd: int, size: int) -> IO[bytes]:  #49 (line in Coconut source)
    """
    fdRead :: Fd -> ByteCount -> IO ByteString
    -- some of what there is, up to size bytes; raises an IOError that
    --  isEOFError at the end
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fdRead", lambda: _read(fd, size))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdRead)  #49 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def fdWrite(fd: int, data: bytes) -> IO[int]:  #58 (line in Coconut source)
    """
    fdWrite :: Fd -> ByteString -> IO ByteCount
    -- writes some of the bytes, and returns how many
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("fdWrite", lambda: _os.write(fd, data))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdWrite)  #58 (line in Coconut source)


__all__ = [  #66 (line in Coconut source)
    "fdRead",  #67 (line in Coconut source)
    "fdWrite",  #68 (line in Coconut source)
    "AppendOnWrite",  #69 (line in Coconut source)
    "closeFd",  #70 (line in Coconut source)
    "CloseOnExec",  #71 (line in Coconut source)
    "createFile",  #72 (line in Coconut source)
    "createFileAt",  #73 (line in Coconut source)
    "createPipe",  #74 (line in Coconut source)
    "defaultFileFlags",  #75 (line in Coconut source)
    "dup",  #76 (line in Coconut source)
    "dupTo",  #77 (line in Coconut source)
    "FdOption",  #78 (line in Coconut source)
    "fdSeek",  #79 (line in Coconut source)
    "fdToHandle",  #80 (line in Coconut source)
    "FileLock",  #81 (line in Coconut source)
    "getLock",  #82 (line in Coconut source)
    "handleToFd",  #83 (line in Coconut source)
    "LockRequest",  #84 (line in Coconut source)
    "NonBlockingRead",  #85 (line in Coconut source)
    "openFd",  #86 (line in Coconut source)
    "openFdAt",  #87 (line in Coconut source)
    "OpenFileFlags",  #88 (line in Coconut source)
    "OpenMode",  #89 (line in Coconut source)
    "queryFdOption",  #90 (line in Coconut source)
    "ReadLock",  #91 (line in Coconut source)
    "ReadOnly",  #92 (line in Coconut source)
    "ReadWrite",  #93 (line in Coconut source)
    "setFdOption",  #94 (line in Coconut source)
    "setLock",  #95 (line in Coconut source)
    "stdError",  #96 (line in Coconut source)
    "stdInput",  #97 (line in Coconut source)
    "stdOutput",  #98 (line in Coconut source)
    "SynchronousWrites",  #99 (line in Coconut source)
    "Unlock",  #100 (line in Coconut source)
    "waitToSetLock",  #101 (line in Coconut source)
    "WriteLock",  #102 (line in Coconut source)
    "WriteOnly"]  #103 (line in Coconut source)
