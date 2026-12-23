#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd36a34bf

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/Read.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar.Read: a tar archive's entries, from its bytes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import re as _re  #5 (line in Coconut source)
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
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import BlockDevice  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import CharacterDevice  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entries  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import EntryContent  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Format  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GnuFormat  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import LinkTarget  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NamedPipe  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Ownership  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import TarPath  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import UstarFormat  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import V7Format  #9 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import unfoldEntries  #9 (line in Coconut source)


class FormatError(Exception):  #33 (line in Coconut source)
    """
    data FormatError
      = TruncatedArchive | ShortTrailer | BadTrailer | TrailingJunk | ChecksumIncorrect
      | NotTarFormat | UnrecognisedTarFormat | HeaderBadNumericEncoding
    """  #38 (line in Coconut source)
    _problem = ""  #39 (line in Coconut source)

    def __str__(self) -> str:  #41 (line in Coconut source)
        return self._problem  #41 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #43 (line in Coconut source)
        return type(self) is type(other)  #43 (line in Coconut source)


    def __hash__(self) -> int:  #45 (line in Coconut source)
        return hash(type(self))  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

class TruncatedArchive(FormatError):  #48 (line in Coconut source)
    """TruncatedArchive :: FormatError"""  #49 (line in Coconut source)
    _problem = "truncated tar archive"  #50 (line in Coconut source)


class ShortTrailer(FormatError):  #53 (line in Coconut source)
    """ShortTrailer :: FormatError"""  #54 (line in Coconut source)
    _problem = "short tar trailer"  #55 (line in Coconut source)


class BadTrailer(FormatError):  #58 (line in Coconut source)
    """BadTrailer :: FormatError"""  #59 (line in Coconut source)
    _problem = "bad tar trailer"  #60 (line in Coconut source)


class TrailingJunk(FormatError):  #63 (line in Coconut source)
    """TrailingJunk :: FormatError"""  #64 (line in Coconut source)
    _problem = "tar file has trailing junk"  #65 (line in Coconut source)


class ChecksumIncorrect(FormatError):  #68 (line in Coconut source)
    """ChecksumIncorrect :: FormatError"""  #69 (line in Coconut source)
    _problem = "tar checksum error"  #70 (line in Coconut source)


class NotTarFormat(FormatError):  #73 (line in Coconut source)
    """NotTarFormat :: FormatError"""  #74 (line in Coconut source)
    _problem = "data is not in tar format"  #75 (line in Coconut source)


class UnrecognisedTarFormat(FormatError):  #78 (line in Coconut source)
    """UnrecognisedTarFormat :: FormatError"""  #79 (line in Coconut source)
    _problem = "tar entry not in a recognised format"  #80 (line in Coconut source)


class HeaderBadNumericEncoding(FormatError):  #83 (line in Coconut source)
    """HeaderBadNumericEncoding :: FormatError"""  #84 (line in Coconut source)
    _problem = "tar header is malformed (bad numeric encoding)"  #85 (line in Coconut source)


# Headers:

_OCTAL = _re.compile(br" *([0-7]*)(?:[ \0].*)?", _re.DOTALL)  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _number(field: bytes) -> int:  #93 (line in Coconut source)
    """A number in octal, or (as GNU's tar has large ones) in binary."""  #94 (line in Coconut source)
    if field[0] == 0x80:  #95 (line in Coconut source)
        return _coconut_tail_call_of(int.from_bytes)(field[1:], "big")  #96 (line in Coconut source)
    if field[0] == 0xFF:  #97 (line in Coconut source)
        return _coconut_tail_call_of(int.from_bytes)(field, "big", signed=True)  #98 (line in Coconut source)
    found = _OCTAL.fullmatch(field)  #99 (line in Coconut source)
    if found is None:  #100 (line in Coconut source)
        raise HeaderBadNumericEncoding()  #101 (line in Coconut source)
    return int(found[1] or b"0", 8)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #93 (line in Coconut source)


def _string(field: bytes) -> bytes:  #105 (line in Coconut source)
    return field.partition(b"\0")[0]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_string)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def _text(field: bytes) -> str:  #108 (line in Coconut source)
    return _coconut_tail_call_of(_string(field).decode)("utf-8", "surrogateescape")  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #108 (line in Coconut source)


def _is_correct(header: bytes) -> bool:  #111 (line in Coconut source)
    try:  #112 (line in Coconut source)
        checksum = _number(header[148:156])  #113 (line in Coconut source)
    except HeaderBadNumericEncoding:  #114 (line in Coconut source)
        raise NotTarFormat() from None  #115 (line in Coconut source)
    return checksum == sum(header[:148]) + 8 * 0x20 + sum(header[156:])  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_correct)  #111 (line in Coconut source)


_FORMATS: T.Dict[bytes, Format] = {  #119 (line in Coconut source)
    b"\0" * 8: V7Format(),  #120 (line in Coconut source)
    b"ustar\x0000": UstarFormat(),  #121 (line in Coconut source)
    b"ustar  \0": GnuFormat()}  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


def _checked_format(header: bytes) -> Format:  #126 (line in Coconut source)
    found = _FORMATS.get(header[257:265])  #127 (line in Coconut source)
    if _is_correct(header):  #128 (line in Coconut source)
        if found is None:  #129 (line in Coconut source)
            raise UnrecognisedTarFormat()  #130 (line in Coconut source)
        return found  #131 (line in Coconut source)
    raise NotTarFormat() if found is None else ChecksumIncorrect()  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked_format)  #126 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _content_of(code: str, fmt: Format, header: bytes, content: bytes, size: int) -> EntryContent:  #135 (line in Coconut source)
        """What an entry is, by its type's code."""  #135 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('2 code, fmt, header, content, size', {"code": 'str', "fmt": 'Format', "header": 'bytes', "content": 'bytes', "size": 'int', "return": 'EntryContent'})  #136 (line in Coconut source)
    def _content_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)
        """What an entry is, by its type's code."""  #135 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #135 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if TYPE_CHECKING:  #138 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #138 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #138 (line in Coconut source)
                content = _coconut_sentinel  #138 (line in Coconut source)
                size = _coconut_sentinel  #138 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #138 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #138 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_1  #138 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_2  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_check_0 = False  #138 (line in Coconut source)
                if not _coconut_match_check_0:  #138 (line in Coconut source)
                    if _coconut_match_temp_0 == "\0":  #138 (line in Coconut source)
                        _coconut_match_check_0 = True  #138 (line in Coconut source)

                if not _coconut_match_check_0:  #138 (line in Coconut source)
                    if _coconut_match_temp_0 == "0":  #138 (line in Coconut source)
                        _coconut_match_check_0 = True  #138 (line in Coconut source)


            if _coconut_match_check_0:  #138 (line in Coconut source)
                content = _coconut_match_set_name_content  #138 (line in Coconut source)
                size = _coconut_match_set_name_size  #138 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(content, size)  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_sentinel  #139 (line in Coconut source)
                header = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                if _coconut_match_args[0] == "1":  #139 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #139 (line in Coconut source)
                    if not _coconut_match_kwargs:  #139 (line in Coconut source)
                        _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                header = _coconut_match_set_name_header  #139 (line in Coconut source)

                return _coconut_tail_call_of(HardLink)(LinkTarget(_string(header[157:257])))  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_sentinel  #140 (line in Coconut source)
                header = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                if _coconut_match_args[0] == "2":  #140 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #140 (line in Coconut source)
                    if not _coconut_match_kwargs:  #140 (line in Coconut source)
                        _coconut_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                header = _coconut_match_set_name_header  #140 (line in Coconut source)

                return _coconut_tail_call_of(SymbolicLink)(LinkTarget(_string(header[157:257])))  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #141 (line in Coconut source)
                code = _coconut_sentinel  #141 (line in Coconut source)
                content = _coconut_sentinel  #141 (line in Coconut source)
                size = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #141 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #141 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, V7Format):  #141 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_3, V7Format, 'V7Format', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_4  #141 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_5  #141 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                code = _coconut_match_set_name_code  #141 (line in Coconut source)
                content = _coconut_match_set_name_content  #141 (line in Coconut source)
                size = _coconut_match_set_name_size  #141 (line in Coconut source)

                return _coconut_tail_call_of(OtherEntryType)(code, content, size)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_sentinel  #142 (line in Coconut source)
                header = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                if _coconut_match_args[0] == "3":  #142 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                header = _coconut_match_set_name_header  #142 (line in Coconut source)

                return _coconut_tail_call_of(CharacterDevice)(_number(header[329:337]), _number(header[337:345]))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_header = _coconut_sentinel  #143 (line in Coconut source)
                header = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("header" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                if _coconut_match_args[0] == "4":  #143 (line in Coconut source)
                    _coconut_match_set_name_header = _coconut_match_args[2]  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                header = _coconut_match_set_name_header  #143 (line in Coconut source)

                return _coconut_tail_call_of(BlockDevice)(_number(header[329:337]), _number(header[337:345]))  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
            if _coconut_match_args_len == 5:  #144 (line in Coconut source)
                if _coconut_match_args[0] == "5":  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)

                return _coconut_tail_call_of(Directory)()  #144 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
            if _coconut_match_args_len == 5:  #145 (line in Coconut source)
                if _coconut_match_args[0] == "6":  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)

                return _coconut_tail_call_of(NamedPipe)()  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #146 (line in Coconut source)
                content = _coconut_sentinel  #146 (line in Coconut source)
                size = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                if _coconut_match_args[0] == "7":  #146 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #146 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #146 (line in Coconut source)
                    _coconut_match_set_name_content = _coconut_match_temp_7  #146 (line in Coconut source)
                    _coconut_match_set_name_size = _coconut_match_temp_8  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_match_check_0:  #146 (line in Coconut source)
                content = _coconut_match_set_name_content  #146 (line in Coconut source)
                size = _coconut_match_set_name_size  #146 (line in Coconut source)

                return _coconut_tail_call_of(NormalFile)(content, size)  #146 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_sentinel  #147 (line in Coconut source)
                code = _coconut_sentinel  #147 (line in Coconut source)
                content = _coconut_sentinel  #147 (line in Coconut source)
                size = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("code" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("content" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("size" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("content")  #147 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("size")  #147 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_match_temp_9  #147 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_10  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                code = _coconut_match_set_name_code  #147 (line in Coconut source)
                content = _coconut_match_set_name_content  #147 (line in Coconut source)
                size = _coconut_match_set_name_size  #147 (line in Coconut source)

                return _coconut_tail_call_of(OtherEntryType)(code, content, size)  #147 (line in Coconut source)


# Archives:


        if _coconut_match_check_0 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _content_of:', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




if TYPE_CHECKING:  #152 (line in Coconut source)
    _Take = _coconut.TypeAliasType("_Take", '_coconut.typing.Callable[[int, _coconut.typing.Optional[int]], bytes]')  # type: _coconut.typing.TypeAlias  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    _Take = _coconut_type_alias('_Take', '_coconut.typing.Callable[[int, _coconut.typing.Optional[int]], bytes]', _coconut.globals())  #152 (line in Coconut source)



def _entry_at(take: _Take, offset: int) -> (_coconut.typing.Tuple[Entry, int]):  #155 (line in Coconut source)
    """The entry whose header is at offset, and where the next one is."""  #156 (line in Coconut source)
    header = take(offset, 512)  #157 (line in Coconut source)
    fmt = _checked_format(header)  #158 (line in Coconut source)
    size = _number(header[124:136])  #159 (line in Coconut source)
    entry = GenEntry(  #160 (line in Coconut source)
        TarPath(_string(header[:100]), _string(header[345:500])),  #161 (line in Coconut source)
        _content_of(chr(header[156]), fmt, header, take(offset + 512, size), size),  #162 (line in Coconut source)
        _number(header[100:108]),  #163 (line in Coconut source)
        Ownership(_text(header[265:297]), _text(header[297:329]), _number(header[108:116]), _number(header[116:124])),  #164 (line in Coconut source)
        _number(header[136:148]),  #165 (line in Coconut source)
        fmt)  #166 (line in Coconut source)
    return (entry, offset + 512 + (size + 511) // 512 * 512)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry_at)  #155 (line in Coconut source)


def _check_end(take: _Take, offset: int) -> None:  #171 (line in Coconut source)
    """Checks that there's only a second empty block, and then nothing."""  #172 (line in Coconut source)
    block = take(offset, 512)  #173 (line in Coconut source)
    if len(block) < 512:  #174 (line in Coconut source)
        raise ShortTrailer()  #175 (line in Coconut source)
    if any(block):  #176 (line in Coconut source)
        raise BadTrailer()  #177 (line in Coconut source)
    if take(offset + 512, None).strip(b"\0"):  #178 (line in Coconut source)
        raise TrailingJunk()  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_end)  #171 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _next_at(take: _Take, offset: int) -> Maybe[(_coconut.typing.Tuple[Entry, int])]:  #182 (line in Coconut source)
    header = take(offset, 512)  #183 (line in Coconut source)
    if len(header) < 512:  #184 (line in Coconut source)
        raise TruncatedArchive()  #185 (line in Coconut source)
    if any(header):  #186 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_entry_at(take, offset))  #187 (line in Coconut source)
    _check_end(take, offset + 512)  #188 (line in Coconut source)
    return nothing  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_at)  #182 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def _or_error(take: _Take, offset: int) -> Either[FormatError, Maybe[(_coconut.typing.Tuple[Entry, int])]]:  #192 (line in Coconut source)
    try:  #193 (line in Coconut source)
        return Right(_next_at(take, offset))  #194 (line in Coconut source)
    except FormatError as error:  #195 (line in Coconut source)
        return _coconut_tail_call_of(Left)(error)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_error)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def readFrom(take: _Take) -> Entries[FormatError]:  #199 (line in Coconut source)
    """The entries in something whose bytes take gives, from an offset."""  #200 (line in Coconut source)
    return _coconut_tail_call_of(unfoldEntries)(_coconut_partial(_or_error, take), 0)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFrom)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def read(archive: bytes) -> Entries[FormatError]:  #204 (line in Coconut source)
    """
    read :: ByteString -> Entries FormatError
    -- the entries in an archive, each of which is read when it's needed
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(readFrom)(lambda offset, size: archive[offset:None if size is None else offset + size])  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def takeFrom(handle: T.Any, offset: int, size: _coconut.typing.Optional[int]) -> bytes:  #212 (line in Coconut source)
    """Reads bytes from a place in a file, for readFrom."""  #213 (line in Coconut source)
    handle.seek(offset)  #214 (line in Coconut source)
    if size is None:  #215 (line in Coconut source)
        return _coconut_tail_call_of(handle.read)()  #215 (line in Coconut source)
    return _coconut_tail_call_of(handle.read)(size)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFrom)  #212 (line in Coconut source)


__all__ = [  #218 (line in Coconut source)
    "FormatError",  #219 (line in Coconut source)
    "TruncatedArchive",  #220 (line in Coconut source)
    "ShortTrailer",  #221 (line in Coconut source)
    "BadTrailer",  #222 (line in Coconut source)
    "TrailingJunk",  #223 (line in Coconut source)
    "ChecksumIncorrect",  #224 (line in Coconut source)
    "NotTarFormat",  #225 (line in Coconut source)
    "UnrecognisedTarFormat",  #226 (line in Coconut source)
    "HeaderBadNumericEncoding",  #227 (line in Coconut source)
    "readFrom",  #228 (line in Coconut source)
    "read",  #229 (line in Coconut source)
    "takeFrom"]  #230 (line in Coconut source)
