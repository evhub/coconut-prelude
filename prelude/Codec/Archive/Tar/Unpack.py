#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x809ca506

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Unpack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Unpack: writing an archive's entries as files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import shutil as _shutil  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import Unit  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import UnsafeLinkTarget  #11 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkEntrySecurity  #11 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import raiseProblem  #11 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import decodeLongNames  #12 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntries  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import fromFilePathToNative  #13 (line in Coconut source)


def _set_time(path: str, time: int) -> None:  #25 (line in Coconut source)
    try:  #26 (line in Coconut source)
        _os.utime(path, (time, time))  #27 (line in Coconut source)
    except (PermissionError, OverflowError):  #28 (line in Coconut source)
        pass  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_time)  #25 (line in Coconut source)


def _write_file(path: str, content: bytes, entry: T.Any) -> None:  #32 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path) or ".", exist_ok=True)  #33 (line in Coconut source)
    with open(path, "wb") as file:  #34 (line in Coconut source)
        file.write(content)  #35 (line in Coconut source)
    others = _os.stat(path).st_mode & 0o077  #36 (line in Coconut source)
    _os.chmod(path, others | entry.entryPermissions & 0o700)  #37 (line in Coconut source)
    _set_time(path, entry.entryTime)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #32 (line in Coconut source)


def _make_directory(path: str, entry: T.Any) -> None:  #41 (line in Coconut source)
    _os.makedirs(path, exist_ok=True)  #42 (line in Coconut source)
    _set_time(path, entry.entryTime)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_directory)  #41 (line in Coconut source)


def _write_entry(base: str, entry: T.Any) -> _coconut.typing.Iterable[T.Any]:  #46 (line in Coconut source)
    """Writes entry, or gives it back if it's a link, which has to be later."""  #47 (line in Coconut source)
    path = _os.path.join(base, fromFilePathToNative(entry.entryTarPath))  #48 (line in Coconut source)
    _coconut_case_match_to_0 = entry.entryContent  #49 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #50 (line in Coconut source)
        _coconut_match_set_name_content = _coconut_sentinel  #50 (line in Coconut source)
        content = _coconut_sentinel  #50 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, NormalFile):  #50 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, NormalFile, 'NormalFile', 2)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #50 (line in Coconut source)
            _coconut_match_set_name_content = _coconut_match_temp_0[0]  #50 (line in Coconut source)
            _coconut_case_match_check_0 = True  #50 (line in Coconut source)
    if _coconut_case_match_check_0:  #50 (line in Coconut source)
        content = _coconut_match_set_name_content  #50 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
        _write_file(path, content, entry)  #51 (line in Coconut source)
        return []  #52 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #53 (line in Coconut source)
        if TYPE_CHECKING:  #53 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #53 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Directory):  #53 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Directory, 'Directory', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #53 (line in Coconut source)
                _coconut_case_match_check_0 = True  #53 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
            _make_directory(path, entry)  #54 (line in Coconut source)
            return []  #55 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #56 (line in Coconut source)
            _coconut_match_set_name_target = _coconut_sentinel  #56 (line in Coconut source)
            target = _coconut_sentinel  #56 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, HardLink):  #56 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #56 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_2[0]  #56 (line in Coconut source)
                _coconut_case_match_check_0 = True  #56 (line in Coconut source)
        if _coconut_case_match_check_0:  #56 (line in Coconut source)
            target = _coconut_match_set_name_target  #56 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
            return [(True, path, fromFilePathToNative(target)),]  #57 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
            _coconut_match_set_name_target = _coconut_sentinel  #58 (line in Coconut source)
            target = _coconut_sentinel  #58 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SymbolicLink):  #58 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #58 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_3[0]  #58 (line in Coconut source)
                _coconut_case_match_check_0 = True  #58 (line in Coconut source)
        if _coconut_case_match_check_0:  #58 (line in Coconut source)
            target = _coconut_match_set_name_target  #58 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #58 (line in Coconut source)
            return [(False, path, fromFilePathToNative(target)),]  #59 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #60 (line in Coconut source)
        return []  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_entry)  #46 (line in Coconut source)


def _copy(source: str, path: str) -> None:  #64 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path) or ".", exist_ok=True)  #65 (line in Coconut source)
    if _os.path.isdir(source):  #66 (line in Coconut source)
        _shutil.copytree(source, path, dirs_exist_ok=True)  #67 (line in Coconut source)
    else:  #68 (line in Coconut source)
        _shutil.copyfile(source, path)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #64 (line in Coconut source)


def _check_inside(base: str, path: str, target: str) -> None:  #72 (line in Coconut source)
    """
    Checks where a link and its target really are, since some of the
    directories in their paths may be links that were made before it.
    """  #76 (line in Coconut source)
    real = _os.path.realpath(base)  #77 (line in Coconut source)
    directory = _os.path.realpath(_os.path.dirname(path))  #78 (line in Coconut source)
    if not all(  #79 (line in Coconut source)
        (_os.path.commonpath([real, place]) == real  #80 (line in Coconut source)
        for place in (directory, _os.path.realpath(_os.path.join(directory, target))))):  #81 (line in Coconut source)
        raise UnsafeLinkTarget(path)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_inside)  #72 (line in Coconut source)


def _make_symlink(safely: bool, base: str, path: str, target: str) -> None:  #86 (line in Coconut source)
    if safely:  #87 (line in Coconut source)
        _check_inside(base, path, target)  #88 (line in Coconut source)
    _os.makedirs(_os.path.dirname(path) or ".", exist_ok=True)  #89 (line in Coconut source)
    source = _os.path.join(_os.path.dirname(path), target)  #90 (line in Coconut source)
    try:  #91 (line in Coconut source)
        _os.symlink(target, path, target_is_directory=_os.path.isdir(source))  #92 (line in Coconut source)
    except (PermissionError, NotImplementedError):  #93 (line in Coconut source)
# (Windows only lets some people make links)
        _copy(source, path)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_symlink)  #86 (line in Coconut source)


def unpackEach(  #98 (line in Coconut source)
    safely: bool,  #99 (line in Coconut source)
    check: _coconut.typing.Callable[[T.Any], Maybe[BaseException]],  #100 (line in Coconut source)
    base: str,  #101 (line in Coconut source)
    entries: GenEntries[Entry, T.Any],  #102 (line in Coconut source)
    ) -> Unit:  #103 (line in Coconut source)
    """Unpacks entries, making links only after everything else."""  #104 (line in Coconut source)
    links = list(flatten(map(_coconut_forward_compose(_coconut_partial(raiseProblem, check), _coconut_partial(_write_entry, base)), decodeLongNames(entries))))  #105 (line in Coconut source)
    consume((_copy(_os.path.join(base, target), path) for is_hard, path, target in links if is_hard))  #106 (line in Coconut source)
    consume((_make_symlink(safely, base, path, target) for is_hard, path, target in links if not is_hard))  #107 (line in Coconut source)
    return ()  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpackEach)  #98 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def unpack(base: str, entries: GenEntries[Entry, T.Any]) -> IO[Unit]:  #111 (line in Coconut source)
    """
    unpack :: Exception e => FilePath -> Entries e -> IO ()
    -- writes the entries' files in a directory. An error in entries is raised,
    --  and so is a FileNameError if one of them would be outside of base
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: unpackEach(True, checkEntrySecurity, base, entries))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpack)  #111 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def unpackAndCheck(  #120 (line in Coconut source)
    check: _coconut.typing.Callable[[GenEntry[bytes, str, str]], Maybe[BaseException]],  #121 (line in Coconut source)
    base: str,  #122 (line in Coconut source)
    entries: GenEntries[Entry, T.Any],  #123 (line in Coconut source)
    ) -> IO[Unit]:  #124 (line in Coconut source)
    """
    unpackAndCheck :: Exception e => (GenEntry ByteString FilePath FilePath -> Maybe SomeException) -> FilePath -> Entries e -> IO ()
    -- unpack, but an entry that check gives an exception for raises it,
    --  instead of one that isn't secure
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: unpackEach(False, check, base, entries))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpackAndCheck)  #120 (line in Coconut source)


__all__ = [  #133 (line in Coconut source)
    "unpackEach",  #134 (line in Coconut source)
    "unpack",  #135 (line in Coconut source)
    "unpackAndCheck"]  #136 (line in Coconut source)
