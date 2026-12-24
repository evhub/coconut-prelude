#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ef046e3

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/LongNames.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.LongNames: paths that are too long for an entry, which
are written in an entry of their own before it.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Nothing  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Done  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Fail  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import FileNameEmpty  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import FileNameOK  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import FileNameTooLong  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntries  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntryContent  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import LinkTarget  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Next  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import TarPath  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import fromLinkTargetToPosixPath  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import fromTarPathToPosixPath  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import longLinkEntry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import longSymLinkEntry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import toTarPath_  #9 (line in Coconut source)
from prelude.Data.Maybe import maybeToList  #31 (line in Coconut source)


class DecodeLongNamesError(Exception):  #34 (line in Coconut source)
    """
    data DecodeLongNamesError = TwoTypeKEntries | TwoTypeLEntries | NoLinkEntryAfterTypeKEntry
    """  #37 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #39 (line in Coconut source)
        return type(self) is type(other)  #39 (line in Coconut source)


    def __hash__(self) -> int:  #41 (line in Coconut source)
        return hash(type(self))  #41 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #41 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

class TwoTypeKEntries(DecodeLongNamesError):  #44 (line in Coconut source)
    """TwoTypeKEntries :: DecodeLongNamesError -- two long links, for one entry"""  #45 (line in Coconut source)

    def __str__(self) -> str:  #47 (line in Coconut source)
        return "two entries in a row have the target of a link"  #47 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class TwoTypeLEntries(DecodeLongNamesError):  #50 (line in Coconut source)
    """TwoTypeLEntries :: DecodeLongNamesError -- two long names, for one entry"""  #51 (line in Coconut source)

    def __str__(self) -> str:  #53 (line in Coconut source)
        return "two entries in a row have a long file name"  #53 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class NoLinkEntryAfterTypeKEntry(DecodeLongNamesError):  #56 (line in Coconut source)
    """NoLinkEntryAfterTypeKEntry :: DecodeLongNamesError"""  #57 (line in Coconut source)

    def __str__(self) -> str:  #59 (line in Coconut source)
        return "the target of a link isn't followed by a link"  #59 (line in Coconut source)


# Writing them:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #59 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

def _encoded_path(path: str) -> (_coconut.typing.Tuple[Maybe[GenEntry[T.Any, TarPath, T.Any]], TarPath]):  #65 (line in Coconut source)
    _coconut_case_match_to_0 = toTarPath_(path)  #66 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #67 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FileNameEmpty):  #67 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, FileNameEmpty, 'FileNameEmpty', 0)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #67 (line in Coconut source)
            _coconut_case_match_check_0 = True  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #67 (line in Coconut source)
        return (nothing, TarPath(b""))  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #68 (line in Coconut source)
        if TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
            _coconut_match_set_name_short = _coconut_sentinel  #68 (line in Coconut source)
            short = _coconut_sentinel  #68 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameOK):  #68 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, FileNameOK, 'FileNameOK', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #68 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_temp_1[0]  #68 (line in Coconut source)
                _coconut_case_match_check_0 = True  #68 (line in Coconut source)
        if _coconut_case_match_check_0:  #68 (line in Coconut source)
            short = _coconut_match_set_name_short  #68 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
            return (nothing, short)  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
            _coconut_match_set_name_short = _coconut_sentinel  #69 (line in Coconut source)
            short = _coconut_sentinel  #69 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FileNameTooLong):  #69 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, FileNameTooLong, 'FileNameTooLong', 1)  # type: _coconut_matched_fields  #69 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #69 (line in Coconut source)
                _coconut_match_set_name_short = _coconut_match_temp_2[0]  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
        if _coconut_case_match_check_0:  #69 (line in Coconut source)
            short = _coconut_match_set_name_short  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return (Just(longLinkEntry(path)), short)  #69 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #66 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FileNameEmpty, 0)[0] or FileNameEmpty) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FileNameOK, 1)[0] or FileNameOK) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FileNameTooLong, 1)[0] or FileNameTooLong):  #66 (line in Coconut source)
                _coconut.match_already_handled()  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #66 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #66 (line in Coconut source)

    raise _coconut_MatchError('match toTarPath_(path):', _coconut_case_match_to_0)  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_path)  #65 (line in Coconut source)


def _encoded_link(link: str) -> (_coconut.typing.Tuple[Maybe[GenEntry[T.Any, TarPath, T.Any]], LinkTarget]):  #72 (line in Coconut source)
    _coconut_case_match_to_1 = toTarPath_(link)  #73 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, FileNameEmpty):  #74 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, FileNameEmpty, 'FileNameEmpty', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #74 (line in Coconut source)
            _coconut_case_match_check_1 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #74 (line in Coconut source)
        return (nothing, LinkTarget(b""))  #74 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING:  #75 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #75 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #75 (line in Coconut source)
            name = _coconut_sentinel  #75 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FileNameOK):  #75 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, FileNameOK, 'FileNameOK', 1)  # type: _coconut_matched_fields  #75 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #75 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_temp_4[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, TarPath):  #75 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, TarPath, 'TarPath', 2)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_6[1] == b""):  #75 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #75 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #75 (line in Coconut source)
        if _coconut_case_match_check_1:  #75 (line in Coconut source)
            name = _coconut_match_set_name_name  #75 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #75 (line in Coconut source)
            return (nothing, LinkTarget(name))  #75 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #76 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #76 (line in Coconut source)
            name = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FileNameOK):  #76 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, FileNameOK, 'FileNameOK', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #76 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_temp_7[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, TarPath):  #76 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, TarPath, 'TarPath', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_9[0]  #76 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_1:  #76 (line in Coconut source)
            name = _coconut_match_set_name_name  #76 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #76 (line in Coconut source)
            return (Just(longSymLinkEntry(link)), LinkTarget(name))  #76 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #77 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #77 (line in Coconut source)
            name = _coconut_sentinel  #77 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, FileNameTooLong):  #77 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_1, FileNameTooLong, 'FileNameTooLong', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #77 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_temp_10[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, TarPath):  #77 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, TarPath, 'TarPath', 2)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12[0]  #77 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_1:  #77 (line in Coconut source)
            name = _coconut_match_set_name_name  #77 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #77 (line in Coconut source)
            return (Just(longSymLinkEntry(link)), LinkTarget(name))  #77 (line in Coconut source)


    raise _coconut_MatchError('match toTarPath_(link):', _coconut_case_match_to_1)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_link)  #72 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #80 (line in Coconut source)

def encodeLongNames(entry: GenEntry[_coconut_typevar_C_0, str, str]) -> T.List[GenEntry[_coconut_typevar_C_0, TarPath, LinkTarget]]:  #80 (line in Coconut source)
    """
    encodeLongNames :: GenEntry content FilePath FilePath -> [GenEntry content TarPath LinkTarget]
    -- the entry, after ones for its path and link if they're too long for it
    """  #84 (line in Coconut source)
    _coconut_case_match_to_2 = entry.entryContent  #85 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #86 (line in Coconut source)
        _coconut_match_set_name_target = _coconut_sentinel  #86 (line in Coconut source)
        target = _coconut_sentinel  #86 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, SymbolicLink):  #86 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, SymbolicLink, 'SymbolicLink', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #86 (line in Coconut source)
            _coconut_match_set_name_target = _coconut_match_temp_13[0]  #86 (line in Coconut source)
            _coconut_case_match_check_2 = True  #86 (line in Coconut source)
    if _coconut_case_match_check_2:  #86 (line in Coconut source)
        target = _coconut_match_set_name_target  #86 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #86 (line in Coconut source)
        link = target  #86 (line in Coconut source)
    else:  #87 (line in Coconut source)
        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #87 (line in Coconut source)
            _coconut_match_set_name_target = _coconut_sentinel  #87 (line in Coconut source)
            target = _coconut_sentinel  #87 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, HardLink):  #87 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, HardLink, 'HardLink', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #87 (line in Coconut source)
                _coconut_match_set_name_target = _coconut_match_temp_14[0]  #87 (line in Coconut source)
                _coconut_case_match_check_2 = True  #87 (line in Coconut source)
        if _coconut_case_match_check_2:  #87 (line in Coconut source)
            target = _coconut_match_set_name_target  #87 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #87 (line in Coconut source)
            link = target  #87 (line in Coconut source)
        else:  #88 (line in Coconut source)
            link = ""  #88 (line in Coconut source)
    long_link, _ = _encoded_link(link)  #89 (line in Coconut source)
    long_path, path = _encoded_path(entry.entryTarPath)  #90 (line in Coconut source)
    return [  #91 (line in Coconut source)
        *maybeToList(long_link),  #92 (line in Coconut source)
        *maybeToList(long_path),  #93 (line in Coconut source)
        entry.__bimap__(const(path), lambda target: _encoded_link(target)[1])]  #94 (line in Coconut source)


# Reading them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeLongNames)  #80 (line in Coconut source)


def _pax_fields(header: bytes) -> T.Any:  #101 (line in Coconut source)
    """The keys and values of a pax header, for as long as it makes sense."""  #102 (line in Coconut source)
    size, space, rest = header.partition(b" ")  #103 (line in Coconut source)
    if not space or not size.isdigit():  #104 (line in Coconut source)
        return []  #105 (line in Coconut source)
    end = int(size) - len(size) - 1  #106 (line in Coconut source)
    key, equals, value = rest[:end - 1].partition(b"=")  #107 (line in Coconut source)
    if not equals or rest[end - 1:end] != b"\n":  #108 (line in Coconut source)
        return []  #109 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [(key, value),], lambda: _pax_fields(rest[end:]))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pax_fields)  #101 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _path_in(content: bytes) -> str:  #113 (line in Coconut source)
    return _coconut_tail_call_of(content.partition(b"\0")[0].decode)("utf-8", "surrogateescape")  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_in)  #113 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    def _names_in(content: GenEntryContent[T.Any, T.Any]) -> (_coconut.typing.Tuple[Maybe[str], Maybe[str]]):  #116 (line in Coconut source)
        """The link and the path that something has for the next entry."""  #116 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType) and _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(OtherEntryType)(content)[0]  #119 (line in Coconut source)
            assert _coconut_case_item_0 == "K"  #119 (line in Coconut source)
            link = _coconut.fields_of(OtherEntryType)(content)[1]  #119 (line in Coconut source)
            return (Just(_path_in(link)), nothing)  #119 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType) and _coconut.bool():  #120 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(OtherEntryType)(content)[0]  #120 (line in Coconut source)
            assert _coconut_case_item_1 == "L"  #120 (line in Coconut source)
            path = _coconut.fields_of(OtherEntryType)(content)[1]  #120 (line in Coconut source)
            return (nothing, Just(_path_in(path)))  #120 (line in Coconut source)
        if _coconut.isinstance(content, OtherEntryType) and _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(OtherEntryType)(content)[0]  #121 (line in Coconut source)
            assert _coconut_case_item_2 == "x"  #121 (line in Coconut source)
            header = _coconut.fields_of(OtherEntryType)(content)[1]  #121 (line in Coconut source)
            _coconut_where_fields_0 = dict(_pax_fields(header))  #122 (line in Coconut source)
            @_coconut_tco  #123 (line in Coconut source)
            def _coconut_where_found_0(key: bytes) -> Maybe[str]:  #123 (line in Coconut source)
                if key in _coconut_where_fields_0:  #123 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_path_in(_coconut_where_fields_0[key]))  #123 (line in Coconut source)
                return nothing  #123 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_found_0, None, lambda: {"bytes": lambda: bytes, "Maybe": lambda: Maybe, "str": lambda: str})  #123 (line in Coconut source)


            return (_coconut_where_found_0(b"linkpath"), _coconut_where_found_0(b"path"))  #121 (line in Coconut source)

        return (nothing, nothing)  #124 (line in Coconut source)


else:  #116 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'GenEntryContent[T.Any, T.Any]', "return": '(_coconut.typing.Tuple[Maybe[str], Maybe[str]])'})  #116 (line in Coconut source)
    def _names_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #116 (line in Coconut source)
        """The link and the path that something has for the next entry."""  #116 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #116 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #116 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OtherEntryType):  #119 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[0] == "K"):  #119 (line in Coconut source)
                        _coconut_match_set_name_link = _coconut_match_temp_16[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                link = _coconut_match_set_name_link  #119 (line in Coconut source)

                return (Just(_path_in(link)), nothing)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], OtherEntryType)) if _coconut_match_args_len == 1 else False  #120 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #120 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, OtherEntryType):  #120 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_18[0] == "L"):  #120 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_18[1]  #120 (line in Coconut source)
                            if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                _coconut_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_match_check_0:  #120 (line in Coconut source)
                    path = _coconut_match_set_name_path  #120 (line in Coconut source)

                    return (nothing, Just(_path_in(path)))  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, OtherEntryType):  #121 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, OtherEntryType, 'OtherEntryType', 3)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[0] == "x"):  #121 (line in Coconut source)
                            _coconut_match_set_name_header = _coconut_match_temp_20[1]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_0 = True  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    header = _coconut_match_set_name_header  #121 (line in Coconut source)

                    _coconut_where_fields_0 = dict(_pax_fields(header))  #122 (line in Coconut source)
                    @_coconut_tco  #123 (line in Coconut source)
                    def _coconut_where_found_0(key: bytes) -> Maybe[str]:  #123 (line in Coconut source)
                        if key in _coconut_where_fields_0:  #123 (line in Coconut source)
                            return _coconut_tail_call_of(Just)(_path_in(_coconut_where_fields_0[key]))  #123 (line in Coconut source)
                        return nothing  #123 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_found_0, None, lambda: {"bytes": lambda: bytes, "Maybe": lambda: Maybe, "str": lambda: str})  #123 (line in Coconut source)


                    return (_coconut_where_found_0(b"linkpath"), _coconut_where_found_0(b"path"))  #121 (line in Coconut source)


        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return (nothing, nothing)  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #116 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _names_in:', _coconut_match_args, _coconut_match_kwargs)  #116 (line in Coconut source)




@_coconut_tco  #127 (line in Coconut source)
def _with_names(entry: Entry, link: Maybe[str], path: Maybe[str]) -> T.Any:  #127 (line in Coconut source)
    """The entry, with the names that were before it, or an error."""  #128 (line in Coconut source)
    named = entry.__bimap__(  #129 (line in Coconut source)
        lambda own: maybe(fromTarPathToPosixPath(own), ident, path),  #130 (line in Coconut source)
        lambda own: maybe(fromLinkTargetToPosixPath(own), ident, link))  #131 (line in Coconut source)
    if link != nothing and not (isinstance)(named.entryContent, (SymbolicLink, HardLink)):  #133 (line in Coconut source)
        return _coconut_tail_call_of(Left)(NoLinkEntryAfterTypeKEntry())  #134 (line in Coconut source)
    return _coconut_tail_call_of(Right)(named)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_names)  #127 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def decodeLongNames(  #138 (line in Coconut source)
    entries: GenEntries[Entry, _coconut_typevar_E_0],  #139 (line in Coconut source)
    ) -> GenEntries[GenEntry[bytes, str, str], Either[_coconut_typevar_E_0, DecodeLongNamesError]]:  #140 (line in Coconut source)
    """
    decodeLongNames :: Entries e -> GenEntries ByteString FilePath FilePath (Either e DecodeLongNamesError)
    -- each entry with its whole path, from GNU's way of writing it or a pax
    --  header, without the entries that those are in
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_decoded)(nothing, nothing, entries)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeLongNames)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _decoded(link: Maybe[str], path: Maybe[str], entries: T.Any) -> T.Any:  #149 (line in Coconut source)
    _coconut_case_match_to_3 = entries  #150 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #151 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #151 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #151 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #151 (line in Coconut source)
        entry = _coconut_sentinel  #151 (line in Coconut source)
        rest = _coconut_sentinel  #151 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Next):  #151 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_3, Next, 'Next', 2)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #151 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_21[0]  #151 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_21[1]  #151 (line in Coconut source)
            _coconut_case_match_check_3 = True  #151 (line in Coconut source)
    if _coconut_case_match_check_3:  #151 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #151 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #151 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #151 (line in Coconut source)
        return _coconut_tail_call_of(_decoded_next)(link, path, entry, rest)  #152 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #153 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #153 (line in Coconut source)
            error = _coconut_sentinel  #153 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Fail):  #153 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_3, Fail, 'Fail', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #153 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_22[0]  #153 (line in Coconut source)
                _coconut_case_match_check_3 = True  #153 (line in Coconut source)
        if _coconut_case_match_check_3:  #153 (line in Coconut source)
            error = _coconut_match_set_name_error  #153 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #153 (line in Coconut source)
            return _coconut_tail_call_of(Fail)(Left(error))  #154 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #155 (line in Coconut source)
        return _coconut_tail_call_of(Done)()  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #149 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _decoded_next(link: Maybe[str], path: Maybe[str], entry: Entry, rest: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #159 (line in Coconut source)
    _coconut_case_match_to_4 = (_names_in(entry.entryContent), link, path)  #160 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #161 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3):  #161 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_case_match_to_4[0]  #161 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #161 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #161 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_23[1]  #161 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_24, Nothing)) and (_coconut.isinstance(_coconut_match_temp_25, Nothing)):  #161 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_27 is not None):  #161 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #161 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #161 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Nothing(), Nothing()), _, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #161 (line in Coconut source)
        _coconut_case_match_to_5 = _with_names(entry, link, path)  #162 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #163 (line in Coconut source)
            _coconut_match_set_name_error = _coconut_sentinel  #163 (line in Coconut source)
            error = _coconut_sentinel  #163 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Left):  #163 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #163 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #163 (line in Coconut source)
                _coconut_match_set_name_error = _coconut_match_temp_28[0]  #163 (line in Coconut source)
                _coconut_case_match_check_5 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_5:  #163 (line in Coconut source)
            error = _coconut_match_set_name_error  #163 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #163 (line in Coconut source)
            return _coconut_tail_call_of(Fail)(Right(error))  #164 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #165 (line in Coconut source)
                _coconut_match_set_name_named = _coconut_sentinel  #165 (line in Coconut source)
                named = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Right):  #165 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #165 (line in Coconut source)
                    _coconut_match_set_name_named = _coconut_match_temp_29[0]  #165 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #165 (line in Coconut source)
            if _coconut_case_match_check_5:  #165 (line in Coconut source)
                named = _coconut_match_set_name_named  #165 (line in Coconut source)
            if _coconut_case_match_check_5 is True:  #165 (line in Coconut source)
                return _coconut_tail_call_of(Next)(named, memoize(1)(lambda: _decoded(nothing, nothing, rest())))  #166 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #162 (line in Coconut source)
                    _coconut.match_already_handled()  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_5)  #162 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_5)  #162 (line in Coconut source)

    else:  #167 (line in Coconut source)
        if not TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence)) else -1  #167 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #167 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3):  #167 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_case_match_to_4[0]  #167 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_case_match_to_4[1]  #167 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 2) and (_coconut.isinstance(_coconut_match_temp_31, Just)):  #167 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_30[0]  #167 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_32, Just)) and (_coconut_match_temp_33 is not None):  #167 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #167 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #167 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((Just(_), _), Just(_), _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #167 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #167 (line in Coconut source)
            return _coconut_tail_call_of(Fail)(Right(TwoTypeKEntries()))  #168 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #169 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #169 (line in Coconut source)
                if TYPE_CHECKING:  #169 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3):  #169 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_case_match_to_4[0]  #169 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_case_match_to_4[2]  #169 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2) and (_coconut.isinstance(_coconut_match_temp_36, Just)):  #169 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_35[1]  #169 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_37, Just)) and (_coconut_match_temp_38 is not None):  #169 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, Just, 'Just', 1)  # type: _coconut_matched_fields  #169 (line in Coconut source)
                            if _coconut_match_temp_39 is not None:  #169 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #169 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #169 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((_, Just(_)), _, Just(_)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #169 (line in Coconut source)
                return _coconut_tail_call_of(Fail)(Right(TwoTypeLEntries()))  #170 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #171 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #171 (line in Coconut source)
                    _coconut_match_set_name_new_link = _coconut_sentinel  #171 (line in Coconut source)
                    _coconut_match_set_name_new_path = _coconut_sentinel  #171 (line in Coconut source)
                    new_link = _coconut_sentinel  #171 (line in Coconut source)
                    new_path = _coconut_sentinel  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3):  #171 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_case_match_to_4[0]  #171 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 2):  #171 (line in Coconut source)
                        _coconut_match_set_name_new_link = _coconut_match_temp_40[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_new_path = _coconut_match_temp_40[1]  #171 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #171 (line in Coconut source)
                if _coconut_case_match_check_4:  #171 (line in Coconut source)
                    new_link = _coconut_match_set_name_new_link  #171 (line in Coconut source)
                    new_path = _coconut_match_set_name_new_path  #171 (line in Coconut source)
                if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #171 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ((new_link, new_path), _, _):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #171 (line in Coconut source)
                return _coconut_tail_call_of(_decoded)(  #172 (line in Coconut source)
                    link if new_link == nothing else new_link, path if new_path == nothing else new_path, rest())  #173 (line in Coconut source)


        if _coconut_case_match_check_4 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) and _coconut.len(_coconut_case_match_to_4) == 3:  #160 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut_case_match_to_4[0]  #160 (line in Coconut source)
                    _coconut_exhaustiveness_field_1 = _coconut_case_match_to_4[1]  #160 (line in Coconut source)
                    _coconut_exhaustiveness_field_2 = _coconut_case_match_to_4[2]  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #160 (line in Coconut source)
                        _coconut.match_already_handled()  #160 (line in Coconut source)
                    else:  #160 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #160 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_4, _coconut_case_match_to_4 if not _coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #160 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_4)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded_next)  #159 (line in Coconut source)


__all__ = [  #177 (line in Coconut source)
    "DecodeLongNamesError",  #178 (line in Coconut source)
    "TwoTypeKEntries",  #179 (line in Coconut source)
    "TwoTypeLEntries",  #180 (line in Coconut source)
    "NoLinkEntryAfterTypeKEntry",  #181 (line in Coconut source)
    "encodeLongNames",  #182 (line in Coconut source)
    "decodeLongNames"]  #183 (line in Coconut source)
