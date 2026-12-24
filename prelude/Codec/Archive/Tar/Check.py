#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5156b5a

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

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



class _SameArgs(Exception):  #41 (line in Coconut source)
    """An exception that equals others with the same fields."""  #42 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #44 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(T.Any, other).args)  #45 (line in Coconut source)


    def __hash__(self) -> int:  #48 (line in Coconut source)
        return hash((type(self), self.args))  #48 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #48 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #48 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_F_1 = _coconut.typing.TypeVar("_coconut_typevar_F_1", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def _check_entries(  #51 (line in Coconut source)
    check: _coconut.typing.Callable[[CheckedEntry], Maybe[_coconut_typevar_F_1]],  #52 (line in Coconut source)
    entries: GenEntries[Entry, _coconut_typevar_E_1],  #53 (line in Coconut source)
    ) -> _Checked[_coconut_typevar_E_1, _coconut_typevar_F_1]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(mapEntries)(lambda entry: maybe(Right(entry), Left, check(entry)), decodeLongNames(entries))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_entries)  #51 (line in Coconut source)


_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #58 (line in Coconut source)

def raiseProblem(check: _coconut.typing.Callable[[_coconut_typevar_X_0], Maybe[BaseException]], entry: _coconut_typevar_X_0) -> _coconut_typevar_X_0:  #58 (line in Coconut source)
    """The entry, unless check has an exception for it."""  #59 (line in Coconut source)
    _coconut_case_match_to_0 = check(entry)  #60 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut_sentinel  #61 (line in Coconut source)
        problem = _coconut_sentinel  #61 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #61 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #61 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_0[0]  #61 (line in Coconut source)
            _coconut_case_match_check_0 = True  #61 (line in Coconut source)
    if _coconut_case_match_check_0:  #61 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #61 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #61 (line in Coconut source)
        raise problem  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        return entry  #64 (line in Coconut source)


# Paths:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseProblem)  #58 (line in Coconut source)


def _posix_parts(path: str) -> T.List[str]:  #70 (line in Coconut source)
    """splitDirectories, for a path with /s."""  #71 (line in Coconut source)
    return ["/",] * path.startswith("/") + [part for part in path.split("/") if part]  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix_parts)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _windows_parts(path: str) -> T.List[str]:  #75 (line in Coconut source)
    return _coconut_tail_call_of(_posix_parts)(path.replace("\\", "/"))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_windows_parts)  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _is_windows_absolute(path: str) -> bool:  #79 (line in Coconut source)
    """Whether path has a drive, even if it's relative to where that one is."""  #80 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        return bool(_ntpath.splitdrive(path)[0]) or path.startswith(("\\\\", "//"))  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_tail_operand_0 = bool(_ntpath.splitdrive(path)[0])  #81 (line in Coconut source)
        if _coconut_tail_operand_0:  #81 (line in Coconut source)
            return _coconut_tail_operand_0  #81 (line in Coconut source)
        return _coconut_tail_call_of(path.startswith)(("\\\\", "//"))  #81 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_windows_absolute)  #79 (line in Coconut source)


_DEVICES = _re.compile(r"(?i)(?:CON|PRN|AUX|NUL|CLOCK\$|CONIN\$|CONOUT\$|(?:COM|LPT)[1-9])(?: *|\..*)")  #84 (line in Coconut source)


def _is_windows_valid(path: str) -> bool:  #87 (line in Coconut source)
    _, rest = _ntpath.splitdrive(path)  #88 (line in Coconut source)
    return (  #89 (line in Coconut source)
        bool(path)  #90 (line in Coconut source)
        and not _re.search(r'[\x00-\x1f:*?><|"]', rest)  #91 (line in Coconut source)
        and not any(map(_DEVICES.fullmatch, _windows_parts(rest))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_windows_valid)  #87 (line in Coconut source)


def _is_posix_valid(path: str) -> bool:  #96 (line in Coconut source)
    return bool(path) and "\0" not in path  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_posix_valid)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _goes_outside(parts: _coconut.typing.Iterable[str], depth: int=0) -> bool:  #99 (line in Coconut source)
    """Whether following parts goes up from where it starts."""  #100 (line in Coconut source)
    while True:  #99 (line in Coconut source)
        _coconut_case_match_to_1 = parts  #100 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #102 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #102 (line in Coconut source)
            rest = _coconut_sentinel  #102 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #102 (line in Coconut source)
            _coconut_match_temp_1 = _coconut.iter(_coconut_case_match_to_1)  #102 (line in Coconut source)
            _coconut_match_temp_2 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_1, _coconut.slice(None, 1)))  #102 (line in Coconut source)
            if (_coconut.len(_coconut_match_temp_2) == 1) and (_coconut_match_temp_2[0] == ".."):  #102 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_1  #102 (line in Coconut source)
                _coconut_case_match_check_1 = True  #102 (line in Coconut source)
        if _coconut_case_match_check_1:  #102 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #102 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #102 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                return depth == 0 or _goes_outside(rest, depth - 1)  #103 (line in Coconut source)
            else:  #103 (line in Coconut source)
                _coconut_tail_operand_1 = depth == 0  #103 (line in Coconut source)
                if _coconut_tail_operand_1:  #103 (line in Coconut source)
                    return _coconut_tail_operand_1  #103 (line in Coconut source)
                try:  #103 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #103 (line in Coconut source)
                except _coconut.NameError:  #103 (line in Coconut source)
                    _coconut_tre_check_0 = False  #103 (line in Coconut source)
                if _coconut_tre_check_0:  #103 (line in Coconut source)
                    (parts, depth,) = (rest, depth - 1,)  #103 (line in Coconut source)
                    continue  #103 (line in Coconut source)
                else:  #103 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth - 1)  #103 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #104 (line in Coconut source)
            if TYPE_CHECKING:  #104 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #104 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #104 (line in Coconut source)
                rest = _coconut_sentinel  #104 (line in Coconut source)
            if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #104 (line in Coconut source)
                _coconut_match_temp_3 = _coconut.iter(_coconut_case_match_to_1)  #104 (line in Coconut source)
                _coconut_match_temp_4 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_3, _coconut.slice(None, 1)))  #104 (line in Coconut source)
                if (_coconut.len(_coconut_match_temp_4) == 1) and (_coconut_match_temp_4[0] == "."):  #104 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_3  #104 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #104 (line in Coconut source)
            if _coconut_case_match_check_1:  #104 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #104 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #104 (line in Coconut source)
                try:  #105 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #105 (line in Coconut source)
                except _coconut.NameError:  #105 (line in Coconut source)
                    _coconut_tre_check_0 = False  #105 (line in Coconut source)
                if _coconut_tre_check_0:  #105 (line in Coconut source)
                    (parts, depth,) = (rest, depth,)  #105 (line in Coconut source)
                    continue  #105 (line in Coconut source)
                else:  #105 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth)  #105 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #106 (line in Coconut source)
            if TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #106 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #106 (line in Coconut source)
                rest = _coconut_sentinel  #106 (line in Coconut source)
            if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Iterable)):  #106 (line in Coconut source)
                _coconut_match_temp_5 = _coconut.iter(_coconut_case_match_to_1)  #106 (line in Coconut source)
                _coconut_match_temp_6 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_5, _coconut.slice(None, 1)))  #106 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_6) == 1:  #106 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5  #106 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_case_match_check_1:  #106 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #106 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #106 (line in Coconut source)
                try:  #107 (line in Coconut source)
                    _coconut_tre_check_0 = _goes_outside is _coconut_recursive_func_0  #107 (line in Coconut source)
                except _coconut.NameError:  #107 (line in Coconut source)
                    _coconut_tre_check_0 = False  #107 (line in Coconut source)
                if _coconut_tre_check_0:  #107 (line in Coconut source)
                    (parts, depth,) = (rest, depth + 1,)  #107 (line in Coconut source)
                    continue  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    return _coconut_tail_call_of(_goes_outside)(rest, depth + 1)  #107 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #108 (line in Coconut source)
            return False  #109 (line in Coconut source)
        return None  #99 (line in Coconut source)




_coconut_recursive_func_0 = _goes_outside  #99 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_goes_outside)  #99 (line in Coconut source)


class FileNameError(_SameArgs):  #115 (line in Coconut source)
    """
    data FileNameError = InvalidFileName FilePath | AbsoluteFileName FilePath | UnsafeLinkTarget FilePath
    """  #118 (line in Coconut source)
    _problem = ""  #119 (line in Coconut source)

    def describe(self, platform: str="") -> str:  #121 (line in Coconut source)
        """What's wrong, on a platform if it's only wrong there."""  #122 (line in Coconut source)
        return self._problem.format(platform and f" {platform}") + repr(self.args[0])  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __str__(self) -> str:  #125 (line in Coconut source)
        return _coconut_tail_call_of(self.describe)()  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

class InvalidFileName(FileNameError):  #128 (line in Coconut source)
    """InvalidFileName :: FilePath -> FileNameError"""  #129 (line in Coconut source)
    _problem = "Invalid{} file name in tar archive: "  #130 (line in Coconut source)


class AbsoluteFileName(FileNameError):  #133 (line in Coconut source)
    """AbsoluteFileName :: FilePath -> FileNameError"""  #134 (line in Coconut source)
    _problem = "Absolute{} file name in tar archive: "  #135 (line in Coconut source)


class UnsafeLinkTarget(FileNameError):  #138 (line in Coconut source)
    """UnsafeLinkTarget :: FilePath -> FileNameError"""  #139 (line in Coconut source)
    _problem = "Unsafe{} link target in tar archive: "  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _check_windows(path: str) -> Maybe[FileNameError]:  #143 (line in Coconut source)
    if _is_windows_absolute(path):  #144 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AbsoluteFileName(path))  #145 (line in Coconut source)
    if not _is_windows_valid(path):  #146 (line in Coconut source)
        return _coconut_tail_call_of(Just)(InvalidFileName(path))  #147 (line in Coconut source)
    if _goes_outside(_windows_parts(path)):  #148 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UnsafeLinkTarget(path))  #148 (line in Coconut source)
    return nothing  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_windows)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _check_path(path: str) -> Maybe[FileNameError]:  #151 (line in Coconut source)
    if path.startswith("/"):  #152 (line in Coconut source)
        return _coconut_tail_call_of(Just)(AbsoluteFileName(path))  #153 (line in Coconut source)
    if not _is_posix_valid(path):  #154 (line in Coconut source)
        return _coconut_tail_call_of(Just)(InvalidFileName(path))  #155 (line in Coconut source)
    if _goes_outside(_posix_parts(path)):  #156 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UnsafeLinkTarget(path))  #157 (line in Coconut source)
    if _os.name == "nt":  #158 (line in Coconut source)
        return _coconut_tail_call_of(_check_windows)(fromFilePathToWindowsPath(path))  #158 (line in Coconut source)
    return nothing  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_path)  #151 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def _link_of(path: str, content: GenEntryContent[T.Any, str]) -> Maybe[str]:  #161 (line in Coconut source)
        """Where an entry at a path links to, from the top of the archive."""  #161 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        if _coconut.isinstance(content, HardLink):  #164 (line in Coconut source)
            _coconut_case_target_0 = _coconut.fields_of(HardLink)(content)[0]  #164 (line in Coconut source)
            return Just(_coconut_case_target_0)  #164 (line in Coconut source)
        if _coconut.isinstance(content, SymbolicLink):  #165 (line in Coconut source)
            _coconut_case_target_1 = _coconut.fields_of(SymbolicLink)(content)[0]  #165 (line in Coconut source)
            return Just(_posixpath.join(_posixpath.dirname(path), _coconut_case_target_1))  #165 (line in Coconut source)
        return nothing  #166 (line in Coconut source)


else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('2 path, content', {"path": 'str', "content": 'GenEntryContent[T.Any, str]', "return": 'Maybe[str]'})  #162 (line in Coconut source)
    def _link_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """Where an entry at a path links to, from the top of the archive."""  #161 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 2:  #164 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, HardLink):  #164 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_8[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                target = _coconut_match_set_name_target  #164 (line in Coconut source)

                return _coconut_tail_call_of(Just)(target)  #164 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("path" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_match_args[0]  #165 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SymbolicLink):  #165 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_target = _coconut_match_temp_10[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                path = _coconut_match_set_name_path  #165 (line in Coconut source)
                target = _coconut_match_set_name_target  #165 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_posixpath.join(_posixpath.dirname(path), target))  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #166 (line in Coconut source)
            if _coconut_match_args_len == 2:  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_match_check_0:  #166 (line in Coconut source)

                return nothing  #166 (line in Coconut source)



        if _coconut_match_check_0 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _link_of:', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




@_coconut_tco  #169 (line in Coconut source)
def checkEntrySecurity(entry: CheckedEntry) -> Maybe[FileNameError]:  #169 (line in Coconut source)
    """
    checkEntrySecurity :: GenEntry ByteString FilePath FilePath -> Maybe FileNameError
    -- a problem if the entry, or what it links to, is outside of the archive
    """  #173 (line in Coconut source)
    own = _check_path(entry.entryTarPath)  #174 (line in Coconut source)
    if own == nothing:  #175 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(nothing, _check_path, _link_of(entry.entryTarPath, entry.entryContent))  #175 (line in Coconut source)
    return own  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntrySecurity)  #169 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def checkSecurity(entries: GenEntries[Entry, _coconut_typevar_E_2]) -> _Checked[_coconut_typevar_E_2, FileNameError]:  #178 (line in Coconut source)
    """
    checkSecurity :: Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) FileNameError)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(checkEntrySecurity, entries)  #182 (line in Coconut source)


# Tarbombs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSecurity)  #178 (line in Coconut source)


class TarBombError(_SameArgs):  #188 (line in Coconut source)
    """
    data TarBombError = TarBombError FilePath FilePath
    -- the directory that everything should be in, and something that isn't
    """  #192 (line in Coconut source)

    def __str__(self) -> str:  #194 (line in Coconut source)
        return f"File in tar archive, {self.args[1]!r}, is not in the expected directory {self.args[0]!r}"  #195 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #195 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def checkEntryTarbomb(expected: str, entry: GenEntry[bytes, str, T.Any]) -> Maybe[TarBombError]:  #198 (line in Coconut source)
    """
    checkEntryTarbomb :: FilePath -> GenEntry ByteString FilePath linkTarget -> Maybe TarBombError
    """  #201 (line in Coconut source)
    _coconut_case_match_to_2 = entry.entryContent  #202 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_sentinel  #203 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, OtherEntryType):  #203 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_2, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        if _coconut_match_temp_12 is not None:  #203 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_temp_12[0]  #203 (line in Coconut source)
            _coconut_case_match_check_2 = True  #203 (line in Coconut source)
    if _coconut_case_match_check_2:  #203 (line in Coconut source)
        _coconut_case_match_check_2 = False  #203 (line in Coconut source)
        if not _coconut_case_match_check_2:  #203 (line in Coconut source)
            if _coconut_match_temp_11 == "g":  #203 (line in Coconut source)
                _coconut_case_match_check_2 = True  #203 (line in Coconut source)

        if not _coconut_case_match_check_2:  #203 (line in Coconut source)
            if _coconut_match_temp_11 == "x":  #203 (line in Coconut source)
                _coconut_case_match_check_2 = True  #203 (line in Coconut source)


    if _coconut_case_match_check_2 is True:  #203 (line in Coconut source)
        return nothing  #204 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #205 (line in Coconut source)
        top = _posix_parts(entry.entryTarPath)[:1]  #206 (line in Coconut source)
        if top == [expected,]:  #207 (line in Coconut source)
            return nothing  #207 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TarBombError(expected, entry.entryTarPath))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntryTarbomb)  #198 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #210 (line in Coconut source)
def checkTarbomb(expected: str, entries: GenEntries[Entry, _coconut_typevar_E_3]) -> _Checked[_coconut_typevar_E_3, TarBombError]:  #210 (line in Coconut source)
    """
    checkTarbomb :: FilePath -> Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) TarBombError)
    -- checks that everything is in the directory with that name
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(_coconut_partial(checkEntryTarbomb, expected), entries)  #215 (line in Coconut source)


# Portability:

#: type PortabilityPlatform = String -- "unix" or "windows"
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkTarbomb)  #210 (line in Coconut source)


PortabilityPlatform = str  #221 (line in Coconut source)


class PortabilityError(_SameArgs):  #224 (line in Coconut source)
    """
    data PortabilityError
      = NonPortableFormat Format
      | NonPortableFileType
      | NonPortableEntryNameChar FilePath
      | NonPortableFileName PortabilityPlatform FileNameError
    """  #231 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    def _format_name(fmt: Format) -> str:  #234 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #234 (line in Coconut source)
            if _coconut.isinstance(fmt, _coconut.unhandled_data_type(V7Format, 0)[0] or V7Format) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(UstarFormat, 0)[0] or UstarFormat) or _coconut.isinstance(fmt, _coconut.unhandled_data_type(GnuFormat, 0)[0] or GnuFormat):  #234 (line in Coconut source)
                pass  #234 (line in Coconut source)
            else:  #234 (line in Coconut source)
                _coconut.match_must_be_total(fmt)  #234 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(V7Format, _coconut.typing.cast(V7Format, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_0):  #236 (line in Coconut source)
            return "old Unix V7 tar"  #236 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(UstarFormat, _coconut.typing.cast(UstarFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #237 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_1):  #237 (line in Coconut source)
            return "ustar"  #237 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(GnuFormat, _coconut.typing.cast(GnuFormat, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #238 (line in Coconut source)
        if _coconut.is_instance(fmt, _coconut_case_instance_2):  #238 (line in Coconut source)
            return "GNU tar"  #238 (line in Coconut source)


        raise _coconut.NotImplementedError  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    @_coconut_match_params('1 fmt', {"fmt": 'Format', "return": 'str'})  #234 (line in Coconut source)
    def _format_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        if not _coconut_match_check_1:  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, V7Format):  #236 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_1 = True  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)

                return "old Unix V7 tar"  #236 (line in Coconut source)

        if not _coconut_match_check_1:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, UstarFormat):  #237 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, UstarFormat, 'UstarFormat', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_1 = True  #237 (line in Coconut source)
            if _coconut_match_check_1:  #237 (line in Coconut source)

                return "ustar"  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, GnuFormat):  #238 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, GnuFormat, 'GnuFormat', 0)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)

                return "GNU tar"  #238 (line in Coconut source)



        if _coconut_match_check_1 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _format_name:', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




class NonPortableFormat(PortabilityError):  #241 (line in Coconut source)
    """NonPortableFormat :: Format -> PortabilityError"""  #242 (line in Coconut source)

    def __str__(self) -> str:  #244 (line in Coconut source)
        return f"Archive is in the {_format_name(self.args[0])} format"  #244 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #244 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #244 (line in Coconut source)

class NonPortableFileType(PortabilityError):  #247 (line in Coconut source)
    """NonPortableFileType :: PortabilityError"""  #248 (line in Coconut source)

    def __str__(self) -> str:  #250 (line in Coconut source)
        return "Non-portable file type in archive"  #250 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #250 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #250 (line in Coconut source)

class NonPortableEntryNameChar(PortabilityError):  #253 (line in Coconut source)
    """NonPortableEntryNameChar :: FilePath -> PortabilityError"""  #254 (line in Coconut source)

    def __str__(self) -> str:  #256 (line in Coconut source)
        return f"Non-portable character in archive entry name: {self.args[0]!r}"  #256 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #256 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)

class NonPortableFileName(PortabilityError):  #259 (line in Coconut source)
    """NonPortableFileName :: PortabilityPlatform -> FileNameError -> PortabilityError"""  #260 (line in Coconut source)

    @_coconut_tco  #262 (line in Coconut source)
    def __str__(self) -> str:  #262 (line in Coconut source)
        return _coconut_tail_call_of(self.args[1].describe)(self.args[0])  #262 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #262 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #262 (line in Coconut source)

def _name_problems(path: str) -> _coconut.typing.Iterable[PortabilityError]:  #265 (line in Coconut source)
    """What's wrong with a path, on Unix or on Windows."""  #266 (line in Coconut source)
    _coconut_where_windows_0 = fromFilePathToWindowsPath(path)  #279 (line in Coconut source)


    return (  #267 (line in Coconut source)
        NonPortableFileName(platform, error(name))  #268 (line in Coconut source)
        for platform, error, name, wrong in [  #269 (line in Coconut source)
            ("unix", InvalidFileName, path, not _is_posix_valid(path)),  #270 (line in Coconut source)
            ("windows", InvalidFileName, _coconut_where_windows_0, not _is_windows_valid(_coconut_where_windows_0)),  #271 (line in Coconut source)
            ("unix", AbsoluteFileName, path, path.startswith("/")),  #272 (line in Coconut source)
            ("windows", AbsoluteFileName, _coconut_where_windows_0, _is_windows_absolute(_coconut_where_windows_0)),  #273 (line in Coconut source)
            ("unix", InvalidFileName, path, ".." in _posix_parts(path)),  #274 (line in Coconut source)
            ("windows", InvalidFileName, _coconut_where_windows_0, ".." in _windows_parts(_coconut_where_windows_0))]  #275 (line in Coconut source)
        if wrong)  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_problems)  #265 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def checkEntryPortability(entry: GenEntry[bytes, str, T.Any]) -> Maybe[PortabilityError]:  #282 (line in Coconut source)
    """
    checkEntryPortability :: GenEntry ByteString FilePath linkTarget -> Maybe PortabilityError
    -- a problem if the entry has something that not every system can unpack
    """  #286 (line in Coconut source)
    if entry.entryFormat != UstarFormat():  #287 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableFormat(entry.entryFormat))  #288 (line in Coconut source)
    if not (isinstance)(entry.entryContent, (NormalFile, HardLink, SymbolicLink, Directory)):  #289 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableFileType())  #290 (line in Coconut source)
    if not entry.entryTarPath.isascii():  #291 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NonPortableEntryNameChar(entry.entryTarPath))  #292 (line in Coconut source)
    problem = next(iter(_name_problems(entry.entryTarPath)), None)  #293 (line in Coconut source)
    if problem is None:  #294 (line in Coconut source)
        return nothing  #294 (line in Coconut source)
    return _coconut_tail_call_of(Just)(problem)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkEntryPortability)  #282 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def checkPortability(entries: GenEntries[Entry, _coconut_typevar_E_4]) -> _Checked[_coconut_typevar_E_4, PortabilityError]:  #297 (line in Coconut source)
    """
    checkPortability :: Entries e -> GenEntries ByteString FilePath FilePath (Either (Either e DecodeLongNamesError) PortabilityError)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_check_entries)(checkEntryPortability, entries)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkPortability)  #297 (line in Coconut source)


__all__ = [  #304 (line in Coconut source)
    "raiseProblem",  #305 (line in Coconut source)
    "FileNameError",  #306 (line in Coconut source)
    "InvalidFileName",  #307 (line in Coconut source)
    "AbsoluteFileName",  #308 (line in Coconut source)
    "UnsafeLinkTarget",  #309 (line in Coconut source)
    "checkEntrySecurity",  #310 (line in Coconut source)
    "checkSecurity",  #311 (line in Coconut source)
    "TarBombError",  #312 (line in Coconut source)
    "checkEntryTarbomb",  #313 (line in Coconut source)
    "checkTarbomb",  #314 (line in Coconut source)
    "PortabilityPlatform",  #315 (line in Coconut source)
    "PortabilityError",  #316 (line in Coconut source)
    "NonPortableFormat",  #317 (line in Coconut source)
    "NonPortableFileType",  #318 (line in Coconut source)
    "NonPortableEntryNameChar",  #319 (line in Coconut source)
    "NonPortableFileName",  #320 (line in Coconut source)
    "checkEntryPortability",  #321 (line in Coconut source)
    "checkPortability",  #322 (line in Coconut source)
    "CheckedEntry"]  #323 (line in Coconut source)
