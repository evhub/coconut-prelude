#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x575255fd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Csv/Streaming.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Csv.Streaming (from the cassava package): reading CSV records one at a time.

    with open("people.csv", newline="") as file:
        for person in decodeByName(Person, file)[1]:
            ...  # Right(the person) or Left(an error message)

These take the lines of a CSV file, such as an open file, and give their records
as they're needed. A record that can't be converted doesn't stop the ones after
it from being read. (cassava's Records are iterators of Eithers here.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.Data.Csv import DecodeOptions  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import Header  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import HeaderOption  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import NamedRecord  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import HasHeader  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import NoHeader  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import defaultDecodeOptions  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import parseNamedRecord  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import parseRecord  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import _converted  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Csv import _records  # NOQA (re-exported)  #16 (line in Coconut source)

if TYPE_CHECKING:  #30 (line in Coconut source)
    Records = _coconut.TypeAliasType("Records", '_coconut.typing.Iterable[Either[str, T.Any]]')  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Records = _coconut_type_alias('Records', '_coconut.typing.Iterable[Either[str, T.Any]]', _coconut.globals())  #30 (line in Coconut source)



@_coconut_tco  #33 (line in Coconut source)
def decode(tp: T.Any, hasHeader: HeaderOption, lines: _coconut.typing.Iterable[str]) -> Records:  #33 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> ByteString -> Records a
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader, lines)  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #33 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def decodeWith(  #40 (line in Coconut source)
    opts: DecodeOptions,  #41 (line in Coconut source)
    tp: T.Any,  #42 (line in Coconut source)
    hasHeader: HeaderOption,  #43 (line in Coconut source)
    lines: _coconut.typing.Iterable[str]  #44 (line in Coconut source)
    ) -> Records:  #45 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> ByteString -> Records a
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader, lines)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #40 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def decodeWithP(  #52 (line in Coconut source)
    parser: _coconut.typing.Callable[[T.List[str]], Either[str, T.Any]],  #53 (line in Coconut source)
    opts: DecodeOptions,  #54 (line in Coconut source)
    hasHeader: HeaderOption,  #55 (line in Coconut source)
    lines: _coconut.typing.Iterable[str]  #56 (line in Coconut source)
    ) -> Records:  #57 (line in Coconut source)
    """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> ByteString -> Records a
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(_convert)(  #61 (line in Coconut source)
        parser, _coconut_iter_getitem(_records(opts, lines), _coconut.slice(0 if (isinstance)(hasHeader, NoHeader) else 1, None)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithP)  #52 (line in Coconut source)


def _convert(parser: _coconut.typing.Callable[[T.Any], Either], recs: _coconut.typing.Iterable[Either]) -> Records:  #66 (line in Coconut source)
    return (starmap)(  #67 (line in Coconut source)
        lambda i, rec: rec if (isinstance)(rec, Left) else _converted(parser, i, rec.x),  #68 (line in Coconut source)
        enumerate(recs, 1))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #66 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def decodeByName(tp: T.Any, lines: _coconut.typing.Iterable[str]) -> (_coconut.typing.Tuple[Header, Records]):  #72 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => ByteString -> Either String (Header, Records a)
    -- (a file that doesn't start with a header has an empty one, and a Left
    --  as its only record)
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp, lines)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #72 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def decodeByNameWith(  #81 (line in Coconut source)
    opts: DecodeOptions,  #82 (line in Coconut source)
    tp: T.Any,  #83 (line in Coconut source)
    lines: _coconut.typing.Iterable[str]) -> (  #84 (line in Coconut source)
    _coconut.typing.Tuple[Header, Records]):  #85 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> ByteString -> Either String (Header, Records a)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts, lines)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #81 (line in Coconut source)


def decodeByNameWithP(  #92 (line in Coconut source)
    parser: _coconut.typing.Callable[[NamedRecord], Either[str, T.Any]],  #93 (line in Coconut source)
    opts: DecodeOptions,  #94 (line in Coconut source)
    lines: _coconut.typing.Iterable[str]) -> (  #95 (line in Coconut source)
    _coconut.typing.Tuple[Header, Records]):  #96 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> ByteString -> Either String (Header, Records a)
    """  #99 (line in Coconut source)
    recs = iter(_records(opts, lines))  #100 (line in Coconut source)
    first = next(recs, Left("parse error: there is no header"))  #101 (line in Coconut source)
    if (isinstance)(first, Left):  #102 (line in Coconut source)
        return ([], [first,])  #103 (line in Coconut source)
    return (first.x, _convert(lambda rec: parser(dict(zip(first.x, rec))), recs))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #92 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "HasHeader",  #108 (line in Coconut source)
    "NoHeader",  #109 (line in Coconut source)
    "decode",  #110 (line in Coconut source)
    "decodeWith",  #111 (line in Coconut source)
    "decodeWithP",  #112 (line in Coconut source)
    "decodeByName",  #113 (line in Coconut source)
    "decodeByNameWith",  #114 (line in Coconut source)
    "decodeByNameWithP"]  #115 (line in Coconut source)
