#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad2bc763

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/base/windows.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
What Windows does differently with files and pipes: waiting for a file
descriptor to have something to read, or its end; telling if nothing reads
what's written to a pipe any more; log files that can be renamed; and output
that's in an old encoding when it isn't to a console.
Windows' select only takes sockets, so pipes and consoles are looked at again
and again there.
What programs would find in /etc/resolv.conf elsewhere is there too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import errno as _errno  #11 (line in Coconut source)
import importlib as _importlib  #12 (line in Coconut source)
import os as _os  #13 (line in Coconut source)
import select as _select  #14 (line in Coconut source)
import stat as _stat  #15 (line in Coconut source)
import struct as _struct  #16 (line in Coconut source)
import sys as _sys  #17 (line in Coconut source)
import time as _time  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.masking import _interruptible_point  #21 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def is_pipe(fd: int) -> bool:  #25 (line in Coconut source)
    return _coconut_tail_call_of(_stat.S_ISFIFO)(_os.fstat(fd).st_mode)  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_pipe)  #25 (line in Coconut source)


def can_read(fd: int, seconds: _coconut.typing.Optional[float]) -> bool:  #28 (line in Coconut source)
    """Whether there's something to read, or the end, within some seconds (or at some time)."""  #29 (line in Coconut source)
    if _os.name != "nt":  #30 (line in Coconut source)
        return bool(_select.select([fd,], [], [], seconds)[0])  #31 (line in Coconut source)
    start = _time.monotonic()  #32 (line in Coconut source)
    while not _has_arrived(fd):  #33 (line in Coconut source)
        if seconds is not None and _time.monotonic() - start >= seconds:  #34 (line in Coconut source)
            return False  #35 (line in Coconut source)
        _interruptible_point()  #36 (line in Coconut source)
        _time.sleep(0.005)  #37 (line in Coconut source)
    return True  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(can_read)  #28 (line in Coconut source)


def is_closed(err: OSError) -> bool:  #41 (line in Coconut source)
    """Whether writing failed because nothing reads from the pipe any more."""  #42 (line in Coconut source)
    return (_coconut.isinstance)(err, BrokenPipeError) or _os.name == "nt" and err.errno == _errno.EINVAL  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_closed)  #41 (line in Coconut source)


def _has_arrived(fd: int) -> bool:  #46 (line in Coconut source)
    """can_read(fd, 0), on Windows."""  #47 (line in Coconut source)
    # (Pyright only knows about these there)
    msvcrt: T.Any = _importlib.import_module("msvcrt")  #49 (line in Coconut source)
    ctypes: T.Any = _importlib.import_module("ctypes")  #50 (line in Coconut source)
    if not is_pipe(fd):  #51 (line in Coconut source)
        return not _os.isatty(fd) or bool(msvcrt.kbhit())  #52 (line in Coconut source)
    available = ctypes.c_ulong(0)  #53 (line in Coconut source)
    is_open = ctypes.windll.kernel32.PeekNamedPipe(  #54 (line in Coconut source)
        ctypes.c_void_p(msvcrt.get_osfhandle(fd)),  #55 (line in Coconut source)
        None,  #56 (line in Coconut source)
        0,  #57 (line in Coconut source)
        None,  #58 (line in Coconut source)
        ctypes.byref(available),  #59 (line in Coconut source)
        None)  #60 (line in Coconut source)
    return available.value > 0 or not is_open  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_arrived)  #46 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def open_appending(path: str) -> int:  #65 (line in Coconut source)
    """
    A file descriptor that writes to the end of a file, which is made if there
    isn't one, and which can still be renamed or removed (which Windows
    doesn't let anybody do to a file that Python opened).
    """  #70 (line in Coconut source)
    if _os.name != "nt":  #71 (line in Coconut source)
        return _coconut_tail_call_of(_os.open)(path, _os.O_CREAT | _os.O_WRONLY | _os.O_APPEND, 0o644)  #72 (line in Coconut source)
    msvcrt: T.Any = _importlib.import_module("msvcrt")  #73 (line in Coconut source)
    ctypes: T.Any = _importlib.import_module("ctypes")  #74 (line in Coconut source)
    create = ctypes.WinDLL("kernel32", use_last_error=True).CreateFileW  #75 (line in Coconut source)
    create.restype = ctypes.c_void_p  # NOQA (how ctypes is told)  #76 (line in Coconut source)
    handle = create(  #77 (line in Coconut source)
        path,  #78 (line in Coconut source)
        _FILE_APPEND_DATA | _SYNCHRONIZE,  #79 (line in Coconut source)
        _FILE_SHARE_ALL,  #80 (line in Coconut source)
        None,  #81 (line in Coconut source)
        _OPEN_ALWAYS,  #82 (line in Coconut source)
        _FILE_ATTRIBUTE_NORMAL,  #83 (line in Coconut source)
        None)  #84 (line in Coconut source)
    if handle in (None, ctypes.c_void_p(-1).value):  #86 (line in Coconut source)
        raise ctypes.WinError(ctypes.get_last_error(), path)  #87 (line in Coconut source)
    return _coconut_tail_call_of(msvcrt.open_osfhandle)(handle, _os.O_APPEND)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open_appending)  #65 (line in Coconut source)


_FILE_APPEND_DATA = 0x4  #91 (line in Coconut source)


def write_report(text: str) -> Unit:  #94 (line in Coconut source)
    """
    Writes to stdout, with a ? for each character that its encoding doesn't have,
    since a report with a ✓ in it shouldn't fail because of where it goes.
    """  #98 (line in Coconut source)
    encoding = ("utf-8" if (__coconut_none_coalesce_0__ := getattr(_sys.stdout, "encoding", None)) is None else __coconut_none_coalesce_0__)  #99 (line in Coconut source)
    _sys.stdout.write(text.encode(encoding, "replace").decode(encoding))  #100 (line in Coconut source)
    return ()  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_report)  #94 (line in Coconut source)


_SYNCHRONIZE = 0x100000  #104 (line in Coconut source)
_FILE_SHARE_ALL = 0x7  #105 (line in Coconut source)
_OPEN_ALWAYS = 4  #106 (line in Coconut source)
_FILE_ATTRIBUTE_NORMAL = 0x80  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def dns_servers() -> _coconut.typing.Sequence[str]:  #110 (line in Coconut source)
    """The addresses of the servers that Windows asks for the addresses of hosts."""  #111 (line in Coconut source)
    ctypes: T.Any = _importlib.import_module("ctypes")  #112 (line in Coconut source)
    get_params = ctypes.windll.iphlpapi.GetNetworkParams  #113 (line in Coconut source)
    size = ctypes.c_ulong(0)  #114 (line in Coconut source)
    # (first, it only says how much room it needs)
    get_params(None, ctypes.byref(size))  #116 (line in Coconut source)
    info = ctypes.create_string_buffer(size.value)  #117 (line in Coconut source)
    failed = get_params(info, ctypes.byref(size))  #118 (line in Coconut source)
    if failed:  #119 (line in Coconut source)
        raise ctypes.WinError(failed)  #120 (line in Coconut source)
    return _coconut_tail_call_of(_addresses_in)(info.raw, ctypes.addressof(info), _SERVERS)  #121 (line in Coconut source)


#: where a FIXED_INFO has its first IP_ADDR_STRING: after two names of 132 bytes, and a
#: pointer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dns_servers)  #110 (line in Coconut source)


_SERVERS = 264 + _struct.calcsize("P")  #126 (line in Coconut source)


def _addresses_in(raw: bytes, base: int, start: int) -> _coconut.typing.Sequence[str]:  #129 (line in Coconut source)
    """A list of IP_ADDR_STRINGs: each has a pointer to the next, and an address in 16 bytes."""  #130 (line in Coconut source)
    pointer = _struct.calcsize("P")  #131 (line in Coconut source)
    (following,) = _struct.unpack_from("P", raw, start)  #132 (line in Coconut source)
    address = raw[start + pointer:start + pointer + 16].split(b"\0")[0].decode("ascii")  #133 (line in Coconut source)
    others = _addresses_in(raw, base, following - base) if following else ()  #134 (line in Coconut source)
    return [address, *others] if address else others  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addresses_in)  #129 (line in Coconut source)


def lock_file(fd: int, exclusive: bool) -> bool:  #138 (line in Coconut source)
    """
    Locks a file, for this descriptor's owner alone or for those that share it,
    without waiting: whether nobody else has it. Closing the file unlocks it.
    """  #142 (line in Coconut source)
    if _os.name != "nt":  #143 (line in Coconut source)
        import fcntl  #144 (line in Coconut source)
        try:  #145 (line in Coconut source)
            fcntl.flock(  #146 (line in Coconut source)
                fd, (fcntl.LOCK_EX if exclusive else fcntl.LOCK_SH) | fcntl.LOCK_NB)  #147 (line in Coconut source)
        except BlockingIOError:  #149 (line in Coconut source)
            return False  #150 (line in Coconut source)
        return True  #151 (line in Coconut source)
    msvcrt: T.Any = _importlib.import_module("msvcrt")  #152 (line in Coconut source)
    ctypes: T.Any = _importlib.import_module("ctypes")  #153 (line in Coconut source)
    # (an OVERLAPPED: where the lock starts, which is the start of the file)
    overlapped = ctypes.create_string_buffer(  #155 (line in Coconut source)
        2 * _struct.calcsize("P") + 8 + _struct.calcsize("P"))  #156 (line in Coconut source)
    locked = ctypes.WinDLL("kernel32", use_last_error=True).LockFileEx(  #158 (line in Coconut source)
        ctypes.c_void_p(msvcrt.get_osfhandle(fd)),  #159 (line in Coconut source)
        _LOCKFILE_FAIL_IMMEDIATELY | (_LOCKFILE_EXCLUSIVE_LOCK if exclusive else 0),  #160 (line in Coconut source)
        0,  #161 (line in Coconut source)
        1,  #162 (line in Coconut source)
        0,  #163 (line in Coconut source)
        overlapped)  #164 (line in Coconut source)
    if not locked and ctypes.get_last_error() != _ERROR_LOCK_VIOLATION:  #166 (line in Coconut source)
        raise ctypes.WinError(ctypes.get_last_error())  #167 (line in Coconut source)
    return bool(locked)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lock_file)  #138 (line in Coconut source)


_LOCKFILE_FAIL_IMMEDIATELY = 1  #171 (line in Coconut source)
_LOCKFILE_EXCLUSIVE_LOCK = 2  #172 (line in Coconut source)
_ERROR_LOCK_VIOLATION = 33  #173 (line in Coconut source)


__all__ = [  #176 (line in Coconut source)
    "is_pipe",  #177 (line in Coconut source)
    "can_read",  #178 (line in Coconut source)
    "is_closed",  #179 (line in Coconut source)
    "open_appending",  #180 (line in Coconut source)
    "write_report",  #181 (line in Coconut source)
    "dns_servers",  #182 (line in Coconut source)
    "lock_file"]  #183 (line in Coconut source)
