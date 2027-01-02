#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e4c5703

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Check.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Check: checks of an archive's entries, for paths that
would be written outside of the directory that they're unpacked in (which
unpack makes by itself), and for whether every system can read them.

    checkSecurity(Tar.read(archive))    # Entries, that Fail at an unsafe one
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



import ntpath as _ntpath  #9 (line in Coconut source)
import os as _os  #10 (line in Coconut source)
import posixpath as _posixpath  #11 (line in Coconut source)
import re as _re  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import DecodeLongNamesError  #16 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import decodeLongNames  #16 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Format  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntries  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntryContent  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GnuFormat  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import UstarFormat  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import V7Format  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import fromFilePathToWindowsPath  #17 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import mapEntries  #17 (line in Coconut source)

#: an entry whose whole paths are known, as checks get it
if TYPE_CHECKING:  #36 (line in Coconut source)
    CheckedEntry = _coconut.TypeAliasType("CheckedEntry", 'GenEntry[bytes, str, str]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    CheckedEntry = _coconut_type_alias('CheckedEntry', 'GenEntry[bytes, str, str]', _coconut.globals())  #36 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    _Checked = _coconut.TypeAliasType("_Checked", 'GenEntries[CheckedEntry, Either[Either[_coconut_typevar_E_0, DecodeLongNamesError], _coconut_typevar_F_0]]', type_params=(_coconut_typevar_E_0, _coconut_typevar_F_0,))  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _Checked = _coconut_type_alias('_Checked', 'GenEntries[CheckedEntry, Either[Either[_coconut_typevar_E_0, DecodeLongNamesError], _coconut_typevar_F_0]]', _coconut.globals(), None, None, (_coconut_typevar_E_0, _coconut_typevar_F_0,))  #38 (line in Coconut source)



class _SameArgs(Exception):  #43 (line in Coconut source)
    """An exception that equals others with the same fields."""  #44 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #46 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(T.Any, other).args)  #47 (line in Coconut source)


    def __hash__(self) -> int:  #50 (line in Coconut source)
        return hash((type(self), self.args))  #50 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #50 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def _check_entries(  #53 (line in Coconut source)
    check: _coconut.typing.Callable[[CheckedEntry], Maybe[_coconut_typevar_F_1]],  #54 (line in Coconut source)
    entries: GenEntries[Entry, _coconut_typevar_E_1]  #55 (line in Coconut source)
    ) -> _Checked[_coconut_typevar_E_1, _coconut_typevar_F_1]:  #56 (line in Coconut source)
    return _coconut_tail_call_of(mapEntries)(  #57 (line in Coconut source)
        lambda entry: maybe(Right(entry), Left, check(entry)), decodeLongNames(entries))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_entries)  #53 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #62 (line in Coconut source)

def raiseProblem(check: _coconut.typing.Callable[[_coconut_typevar_X_0], Maybe[BaseException]], entry: _coconut_typevar_X_0) -> _coconut_typevar_X_0:  #62 (line in Coconut source)
    """The entry, unless check has an exception for it."""  #63 (line in Coconut source)
    _coconut_case_match_to_0 = check(entry)  #64 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #65 (line in Coconut source)
        problem = _coconut.unmatched  #65 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #65 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #65 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #65 (line in Coconut source)
            _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0:  #65 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        raise problem  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #67 (line in Coconut source)
        return entry  #68 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseProblem)  #62 (line in Coconut source)


def _posix_parts(path: str) -> T.List[str]:  #74 (line in Coconut source)
    """splitDirectories, for a path with /s."""  #75 (line in Coconut source)
    return ["/",] * path.startswith("/") + [part for part in path.split("/") if part]  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix_parts)  #74 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _windows_parts(path: str) -> T.List[str]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(_posix_parts)(path.replace("\\", "/"))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_windows_parts)  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _is_windows_absolute(path: str) -> bool:  #83 (line in Coconut source)
    """Whether path has a drive, even if it's relative to where that one is."""  #84 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        return bool(_ntpath.splitdrive(path)[0]) or path.startswith(("\\\\", "//"))  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        _coconut_tail_operand_0 = bool(_ntpath.splitdrive(path)[0])  #85 (line in Coconut source)
        if _coconut_tail_operand_0:  #85 (line in Coconut source)
            return _coconut_tail_operand_0  #85 (line in Coconut source)
        return _coconut_tail_call_of(path.startswith)(("\\\\", "//"))  #85 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_windows_absolute)  #83 (line in Coconut source)


_DEVICES = _re.compile(  #88 (line in Coconut source)
    r"(?i)(?:CON|PRN|AUX|NUL|CLOCK\$|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9])(?: *|\..*)")  #89 (line in Coconut source)


def _is_windows_valid(path: str) -> bool:  #93 (line in Coconut source)
    _, rest = _ntpath.splitdrive(path)  #94 (line in Coconut source)
    return (  #95 (line in Coconut source)
        bool(path)  #96 (line in Coconut source)
        and not _re.search(r'[\x00-\x1f:*?><|"]', rest)  #97 (line in Coconut source)
        and not any(map(_DEVICES.fullmatch, _windows_parts(rest))))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_windows_valid)  #93 (line in Coconut source)


def _is_posix_valid(path: str) -> bool:  #102 (line in Coconut source)
    return bool(path) and "\0" not in path  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_posix_valid)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _goes_outside(parts: _coconut.typing.Iterable[str], depth: int=0) -> bool:  #105 (line in Coconut source)
    """Whether following parts goes up from where it starts."""  #106 (line in Coconut source)
    while True:  #105 (line in Coconut source)
        _coconut_case_match_to_1 = parts  #106 (line in Coconut source)
        _coconut_match_taken_0 = None  # type: _coconut.typing.Any  #108 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #108 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #108 (line in Coconut source)
            rest = _coconut.unmatched  #108 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #108 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.iter(_coconut_case_match_to_1)  #108 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_1, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #108 (line in Coconut source)
            if (_coconut.len(_coconut_match_temp_2) >= 1) and (_coconut_match_temp_2[0] == ".."):  #108 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_1  #108 (line in Coconut source)
                _coconut_case_match_check_1 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_1:  #108 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #108 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING:  #108 (line in Coconut source)
            rest = _coconut_match_rest(rest, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #108 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #108 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                return depth == 0 or _goes_outside(rest, depth - 1)  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut_tail_operand_1 = depth == 0  #109 (line in Coconut source)
                if _coconut_tail_operand_1:  #109 (line in Coconut source)
                    return _coconut_tail_operand_1  #109 (line in Coconut source)
                try:  #109 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #109 (line in Coconut source)
                except _coconut.NameError:  #109 (line in Coconut source)
                    _coconut_tre_check_0 = False  #109 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #109 (line in Coconut source)
                    (parts, depth,) = (rest, depth - 1,)  #109 (line in Coconut source)
                    continue  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth - 1)  #109 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #110 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #110 (line in Coconut source)
                rest = _coconut.unmatched  #110 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #110 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.iter(_coconut_case_match_to_1)  #110 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_3, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #110 (line in Coconut source)
                if (_coconut.len(_coconut_match_temp_4) >= 1) and (_coconut_match_temp_4[0] == "."):  #110 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_3  #110 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_case_match_check_1:  #110 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #110 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING:  #110 (line in Coconut source)
                rest = _coconut_match_rest(rest, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #110 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #110 (line in Coconut source)
                try:  #111 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #111 (line in Coconut source)
                except _coconut.NameError:  #111 (line in Coconut source)
                    _coconut_tre_check_0 = False  #111 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #111 (line in Coconut source)
                    (parts, depth,) = (rest, depth,)  #111 (line in Coconut source)
                    continue  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth)  #111 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #112 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #112 (line in Coconut source)
                rest = _coconut.unmatched  #112 (line in Coconut source)
            if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)):  #112 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.iter(_coconut_case_match_to_1)  #112 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_taken_0 = _coconut_match_take(_coconut_match_temp_5, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #112 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_6) >= 1:  #112 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5  #112 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_1:  #112 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #112 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING:  #112 (line in Coconut source)
                rest = _coconut_match_rest(rest, _coconut_case_match_to_1, 1, _coconut_match_taken_0)  #112 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #112 (line in Coconut source)
                try:  #113 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #113 (line in Coconut source)
                except _coconut.NameError:  #113 (line in Coconut source)
                    _coconut_tre_check_0 = False  #113 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #113 (line in Coconut source)
                    (parts, depth,) = (rest, depth + 1,)  #113 (line in Coconut source)
                    continue  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth + 1)  #113 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #114 (line in Coconut source)
            return False  #115 (line in Coconut source)
        return None  #105 (line in Coconut source)




_coconut_recursive_func_0 = _goes_outside  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_outside)  #105 (line in Coconut source)


# Security:
class FileNameError(_SameArgs):  #121 (line in Coconut source)
    """
    data FileNameError = InvalidFileName FilePath | AbsoluteFileName FilePath | UnsafeLinkTarget FilePath
    """  #124 (line in Coconut source)
    _problem = ""  #125 (line in Coconut source)

    def describe(self, platform: str="") -> str:  #127 (line in Coconut source)
        """What's wrong, on a platform if it's only wrong there."""  #128 (line in Coconut source)
        return self._problem.format(platform and f" {platform}") + repr(self.args[0])  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __str__(self) -> str:  #131 (line in Coconut source)
        return _coconut_tail_call_of(self.describe)()  #131 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #131 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #131 (line in Coconut source)

class InvalidFileName(FileNameError):  #134 (line in Coconut source)
    """InvalidFileName :: FilePath -> FileNameError"""  #135 (line in Coconut source)
    _problem = "Invalid{} file name in tar archive: "  #136 (line in Coconut source)


class AbsoluteFileName(FileNameError):  #139 (line in Coconut source)
    """AbsoluteFileName :: FilePath -> FileNameError"""  #140 (line in Coconut source)
    _problem = "Absolute{} file name in tar archive: "  #141 (line in Coconut source)


class UnsafeLinkTarget(FileNameError):  #144 (line in Coconut source)
    """UnsafeLinkTarget :: FilePath -> FileNameError"""  #145 (line in Coconut source)
    _problem = "Unsafe{} link target in tar archive: "  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _check_windows(path: str) -> Maybe[FileNameError]:  #149 (line in Coconut source)
    if _is_windows_absolute(path):  #150 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AbsoluteFileName(path))  #151 (line in Coconut source)
    if not _is_windows_valid(path):  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(InvalidFileName(path))  #153 (line in Coconut source)
    if _goes_outside(_windows_parts(path)):  #155 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UnsafeLinkTarget(path))  #155 (line in Coconut source)
    return nothing  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_windows)  #149 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _check_path(path: str) -> Maybe[FileNameError]:  #159 (line in Coconut source)
    if path.startswith("/"):  #160 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AbsoluteFileName(path))  #161 (line in Coconut source)
    if not _is_posix_valid(path):  #162 (line in Coconut source)
        return _coconut_tail_call_of(Just)(InvalidFileName(path))  #163 (line in Coconut source)
    if _goes_outside(_posix_parts(path)):  #164 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UnsafeLinkTarget(path))  #165 (line in Coconut source)
    if _os.name == "nt":  #167 (line in Coconut source)
        return _coconut_tail_call_of(_check_windows)(fromFilePathToWindowsPath(path))  #167 (line in Coconut source)
    return nothing  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_path)  #159 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _link_of(path: str, content: GenEntryContent[T.Any, str]) -> Maybe[str]:  #171 (line in Coconut source)
        """Where an entry at a path links to, from the top of the archive."""  #171 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
        if _coconut.isinstance(content, HardLink):  #174 (line in Coconut source)
            _coconut_case_target_0 = _coconut.data_fields_tuple(_coconut.fields_of(HardLink)(content))[0]  #174 (line in Coconut source)
            return Just(_coconut_case_target_0)  #174 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink):  #175 (line in Coconut source)
            _coconut_case_target_1 = _coconut.data_fields_tuple(_coconut.fields_of(SymbolicLink)(content))[0]  #175 (line in Coconut source)
            return Just(  #175 (line in Coconut source)
                _posixpath.join(_posixpath.dirname(path), _coconut_case_target_1))  #176 (line in Coconut source)
        return nothing  #178 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('2 path, content', {"path": 'str', "content": 'GenEntryContent[T.Any, str]', "return": 'Maybe[str]'})  #171 (line in Coconut source)
    def _link_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """Where an entry at a path links to, from the top of the archive."""  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, HardLink if TYPE_CHECKING or _coconut_type(HardLink) is _coconut_type else _coconut_checkable(HardLink)):  #174 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_8[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #174 (line in Coconut source)
                        _coconut_match_check_0 = None  #174 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, HardLink, 'HardLink', 1, ())  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                target = _coconut_match_set_name_target  #174 (line in Coconut source)

                return _coconut_tail_call_of(Just)(target)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SymbolicLink if TYPE_CHECKING or _coconut_type(SymbolicLink) is _coconut_type else _coconut_checkable(SymbolicLink)):  #175 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_10[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #175 (line in Coconut source)
                        _coconut_match_check_0 = None  #175 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, SymbolicLink, 'SymbolicLink', 1, ())  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                path = _coconut_match_set_name_path  #175 (line in Coconut source)
                target = _coconut_match_set_name_target  #175 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #175 (line in Coconut source)
                    _posixpath.join(_posixpath.dirname(path), target))  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #178 (line in Coconut source)
            if _coconut_match_args_len == 2:  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)

                return nothing  #178 (line in Coconut source)



        if not _coconut_match_check_0:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _link_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #171 (line in Coconut source)




@_coconut_tco  #181 (line in Coconut source)
def checkEntrySecurity(entry: CheckedEntry) -> Maybe[FileNameError]:  #181 (line in Coconut source)
    """
    checkEntrySecurity :: GenEntry ByteString FilePath FilePath -> Maybe FileNameError
    -- a problem if the entry, or what it links to, is outside of the archive
    """  #185 (line in Coconut source)
    own = _check_path(entry.entryTarPath)  #186 (line in Coconut source)
    if own == nothing:  #189 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(nothing, _check_path, _link_of(entry.entryTarPath, entry.entryContent))  #188 (line in Coconut source)
    return own  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntrySecurity)  #181 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def checkSecurity(entries: GenEntries[Entry, _coconut_typevar_E_2]) -> _Checked[_coconut_typevar_E_2, FileNameError]:  #194 (line in Coconut source)
    """
    checkSecurity :: Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) FileNameError)
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(checkEntrySecurity, entries)  #198 (line in Coconut source)


# Tarbombs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSecurity)  #194 (line in Coconut source)


class TarBombError(_SameArgs):  #204 (line in Coconut source)
    """
    data TarBombError = TarBombError FilePath FilePath
    -- the directory that everything should be in, and something that isn't
    """  #208 (line in Coconut source)

    def __str__(self) -> str:  #210 (line in Coconut source)
        return f"File in tar archive, {self.args[1]!r}, is not in the expected directory {self.args[0]!r}"  #211 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #211 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #211 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def checkEntryTarbomb(  #214 (line in Coconut source)
    expected: str,  #215 (line in Coconut source)
    entry: GenEntry[bytes, str, T.Any]  #216 (line in Coconut source)
    ) -> Maybe[TarBombError]:  #217 (line in Coconut source)
    """
    checkEntryTarbomb :: FilePath -> GenEntry ByteString FilePath linkTarget -> Maybe TarBombError
    """  #220 (line in Coconut source)
    _coconut_case_match_to_2 = entry.entryContent  #221 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        _coconut_match_temp_11 = _coconut.unmatched  #222 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, OtherEntryType if TYPE_CHECKING or _coconut_type(OtherEntryType) is _coconut_type else _coconut_checkable(OtherEntryType)):  #222 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #222 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_12[0]  #222 (line in Coconut source)
            _coconut_case_match_check_2 = True  #222 (line in Coconut source)
    if _coconut_case_match_check_2:  #222 (line in Coconut source)
        _coconut_case_match_check_2 = False  #222 (line in Coconut source)
        if not _coconut_case_match_check_2:  #222 (line in Coconut source)
            if _coconut_match_temp_11 == "g":  #222 (line in Coconut source)
                _coconut_case_match_check_2 = True  #222 (line in Coconut source)

        if not _coconut_case_match_check_2:  #222 (line in Coconut source)
            if _coconut_match_temp_11 == "x":  #222 (line in Coconut source)
                _coconut_case_match_check_2 = True  #222 (line in Coconut source)

    if _coconut_case_match_check_2 is True:  #222 (line in Coconut source)
        return nothing  #223 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #224 (line in Coconut source)
        top = _posix_parts(entry.entryTarPath)[:1]  #225 (line in Coconut source)
        if top == [expected,]:  #228 (line in Coconut source)
            return nothing  #227 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TarBombError(expected, entry.entryTarPath))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntryTarbomb)  #214 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def checkTarbomb(  #233 (line in Coconut source)
    expected: str,  #234 (line in Coconut source)
    entries: GenEntries[Entry, _coconut_typevar_E_3]  #235 (line in Coconut source)
    ) -> _Checked[_coconut_typevar_E_3, TarBombError]:  #236 (line in Coconut source)
    """
    checkTarbomb :: FilePath -> Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) TarBombError)
    -- checks that everything is in the directory with that name
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(_coconut_partial(checkEntryTarbomb, expected), entries)  #241 (line in Coconut source)


# Portability:

#: type PortabilityPlatform = String -- "unix" or "windows"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkTarbomb)  #233 (line in Coconut source)


PortabilityPlatform = str  #247 (line in Coconut source)


class PortabilityError(_SameArgs):  #250 (line in Coconut source)
    """
    data PortabilityError
      = NonPortableFormat Format
      | NonPortableFileType
      | NonPortableEntryNameChar FilePath
      | NonPortableFileName PortabilityPlatform FileNameError
    """  #257 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    def _format_name(fmt: Format) -> str:  #260 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #260 (line in Coconut source)
            if _coconut.isinstance(fmt, _coconut.unhandled_data_type(V7Format, 0)[0] or V7Format) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(UstarFormat, 0)[0] or UstarFormat) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(GnuFormat, 0)[0] or GnuFormat):  #260 (line in Coconut source)
                pass  #260 (line in Coconut source)
            else:  #260 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #260 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(V7Format, _coconut.typing.cast(V7Format, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_0):  #262 (line in Coconut source)
            return "old Unix V7 tar"  #262 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(UstarFormat, _coconut.typing.cast(UstarFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_1):  #263 (line in Coconut source)
            return "ustar"  #263 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_2):  #264 (line in Coconut source)
            return "GNU tar"  #264 (line in Coconut source)


        raise _coconut.NotImplementedError  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    @_coconut_match_params('1 fmt', {"fmt": 'Format', "return": 'str'})  #260 (line in Coconut source)
    def _format_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_1:  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, V7Format if TYPE_CHECKING or _coconut_type(V7Format) is _coconut_type else _coconut_checkable(V7Format)):  #262 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_1 = True  #262 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #262 (line in Coconut source)
                        _coconut_match_check_1 = None  #262 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, V7Format, 'V7Format', 0, ())  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)

                return "old Unix V7 tar"  #262 (line in Coconut source)

        if not _coconut_match_check_1:  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, UstarFormat if TYPE_CHECKING or _coconut_type(UstarFormat) is _coconut_type else _coconut_checkable(UstarFormat)):  #263 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_1 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #263 (line in Coconut source)
                        _coconut_match_check_1 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, UstarFormat, 'UstarFormat', 0, ())  #263 (line in Coconut source)
            if _coconut_match_check_1:  #263 (line in Coconut source)

                return "ustar"  #263 (line in Coconut source)

        if not _coconut_match_check_1:  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, GnuFormat if TYPE_CHECKING or _coconut_type(GnuFormat) is _coconut_type else _coconut_checkable(GnuFormat)):  #264 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_1 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #264 (line in Coconut source)
                        _coconut_match_check_1 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, GnuFormat, 'GnuFormat', 0, ())  #264 (line in Coconut source)
            if _coconut_match_check_1:  #264 (line in Coconut source)

                return "GNU tar"  #264 (line in Coconut source)



        if not _coconut_match_check_1:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_name', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #260 (line in Coconut source)




class NonPortableFormat(PortabilityError):  #267 (line in Coconut source)
    """NonPortableFormat :: Format -> PortabilityError"""  #268 (line in Coconut source)

    def __str__(self) -> str:  #270 (line in Coconut source)
        return f"Archive is in the {_format_name(self.args[0])} format"  #270 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #270 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #270 (line in Coconut source)

class NonPortableFileType(PortabilityError):  #273 (line in Coconut source)
    """NonPortableFileType :: PortabilityError"""  #274 (line in Coconut source)

    def __str__(self) -> str:  #276 (line in Coconut source)
        return "Non-portable file type in archive"  #276 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #276 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #276 (line in Coconut source)

class NonPortableEntryNameChar(PortabilityError):  #279 (line in Coconut source)
    """NonPortableEntryNameChar :: FilePath -> PortabilityError"""  #280 (line in Coconut source)

    def __str__(self) -> str:  #282 (line in Coconut source)
        return (f"Non-portable character in archive entry name: {self.args[0]!r}")  #283 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #282 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)

class NonPortableFileName(PortabilityError):  #287 (line in Coconut source)
    """NonPortableFileName :: PortabilityPlatform -> FileNameError -> PortabilityError"""  #288 (line in Coconut source)

    @_coconut_tco  #290 (line in Coconut source)
    def __str__(self) -> str:  #290 (line in Coconut source)
        return _coconut_tail_call_of(self.args[1].describe)(self.args[0])  #290 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #290 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #290 (line in Coconut source)

def _name_problems(path: str) -> _coconut.typing.Iterable[PortabilityError]:  #293 (line in Coconut source)
    """What's wrong with a path, on Unix or on Windows."""  #294 (line in Coconut source)
    _coconut_where_windows_0 = fromFilePathToWindowsPath(path)  #307 (line in Coconut source)


    return (  #295 (line in Coconut source)
        NonPortableFileName(platform, error(name))  #296 (line in Coconut source)
        for platform, error, name, wrong in [  #297 (line in Coconut source)
            ("unix", InvalidFileName, path, not _is_posix_valid(path)),  #298 (line in Coconut source)
            ("windows", InvalidFileName, _coconut_where_windows_0, not _is_windows_valid(_coconut_where_windows_0)),  #299 (line in Coconut source)
            ("unix", AbsoluteFileName, path, path.startswith("/")),  #300 (line in Coconut source)
            ("windows", AbsoluteFileName, _coconut_where_windows_0, _is_windows_absolute(_coconut_where_windows_0)),  #301 (line in Coconut source)
            ("unix", InvalidFileName, path, ".." in _posix_parts(path)),  #302 (line in Coconut source)
            ("windows", InvalidFileName, _coconut_where_windows_0, ".." in _windows_parts(_coconut_where_windows_0))]  #303 (line in Coconut source)
        if wrong)  #305 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_problems)  #293 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def checkEntryPortability(entry: GenEntry[bytes, str, T.Any]) -> Maybe[PortabilityError]:  #310 (line in Coconut source)
    """
    checkEntryPortability :: GenEntry ByteString FilePath linkTarget -> Maybe PortabilityError
    -- a problem if the entry has something that not every system can unpack
    """  #314 (line in Coconut source)
    if entry.entryFormat != UstarFormat():  #315 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableFormat(entry.entryFormat))  #316 (line in Coconut source)
    if not (isinstance)(entry.entryContent, (  #317 (line in Coconut source)
        NormalFile, HardLink, SymbolicLink, Directory)):  #318 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableFileType())  #320 (line in Coconut source)
    if not entry.entryTarPath.isascii():  #321 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableEntryNameChar(entry.entryTarPath))  #322 (line in Coconut source)
    problem = next(iter(_name_problems(entry.entryTarPath)), None)  #323 (line in Coconut source)
    if problem is None:  #324 (line in Coconut source)
        return nothing  #324 (line in Coconut source)
    return _coconut_tail_call_of(Just)(problem)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntryPortability)  #310 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def checkPortability(entries: GenEntries[Entry, _coconut_typevar_E_4]) -> _Checked[_coconut_typevar_E_4, PortabilityError]:  #327 (line in Coconut source)
    """
    checkPortability :: Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) PortabilityError)
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(checkEntryPortability, entries)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPortability)  #327 (line in Coconut source)


__all__ = [  #334 (line in Coconut source)
    "raiseProblem",  #335 (line in Coconut source)
    "FileNameError",  #336 (line in Coconut source)
    "InvalidFileName",  #337 (line in Coconut source)
    "AbsoluteFileName",  #338 (line in Coconut source)
    "UnsafeLinkTarget",  #339 (line in Coconut source)
    "checkEntrySecurity",  #340 (line in Coconut source)
    "checkSecurity",  #341 (line in Coconut source)
    "TarBombError",  #342 (line in Coconut source)
    "checkEntryTarbomb",  #343 (line in Coconut source)
    "checkTarbomb",  #344 (line in Coconut source)
    "PortabilityPlatform",  #345 (line in Coconut source)
    "PortabilityError",  #346 (line in Coconut source)
    "NonPortableFormat",  #347 (line in Coconut source)
    "NonPortableFileType",  #348 (line in Coconut source)
    "NonPortableEntryNameChar",  #349 (line in Coconut source)
    "NonPortableFileName",  #350 (line in Coconut source)
    "checkEntryPortability",  #351 (line in Coconut source)
    "checkPortability",  #352 (line in Coconut source)
    "CheckedEntry"]  #353 (line in Coconut source)
