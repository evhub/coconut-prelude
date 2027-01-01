#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x907b2ff5

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Feed/Import.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Feed.Import (the feed package): reading a feed of any kind.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.base.io import IO  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
import prelude.Data.ByteString as _B  #7 (line in Coconut source)
from prelude.Data.XML.Types import Element  #8 (line in Coconut source)
from prelude.Text.Atom.Feed.Import import elementFeed  #9 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #10 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #10 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #10 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #10 (line in Coconut source)
from prelude.Text.Feed.Types import XMLFeed  #10 (line in Coconut source)
from prelude.Text.RSS.Import import elementToRSS  #11 (line in Coconut source)
from prelude.Text.RSS1.Import import elementToFeed  #12 (line in Coconut source)
from prelude.Text.XML import Document  #13 (line in Coconut source)
from prelude.Text.XML import parseLBS  #13 (line in Coconut source)
from prelude.Text.XML import parseText  #13 (line in Coconut source)
from prelude.Text.XML import toXMLElement  #13 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  #14 (line in Coconut source)

#: class FeedSource
#: -- what parseFeedSource can read: a str, or bytes that are encoded in any
#: --  way that XML can be
if TYPE_CHECKING:  #19 (line in Coconut source)
    FeedSource = _coconut.TypeAliasType("FeedSource", '_coconut.typing.Union[str, bytes]')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    FeedSource = _coconut_type_alias('FeedSource', '_coconut.typing.Union[str, bytes]', _coconut.globals())  #19 (line in Coconut source)



@_coconut_tco  #22 (line in Coconut source)
def readAtom(element: Element) -> Maybe[Feed]:  #22 (line in Coconut source)
    """
    readAtom :: Element -> Maybe Feed
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(elementFeed(element).__fmap__)(AtomFeed)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readAtom)  #22 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def readRSS2(element: Element) -> Maybe[Feed]:  #29 (line in Coconut source)
    """
    readRSS2 :: Element -> Maybe Feed
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(elementToRSS(element).__fmap__)(RSSFeed)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRSS2)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def readRSS1(element: Element) -> Maybe[Feed]:  #36 (line in Coconut source)
    """
    readRSS1 :: Element -> Maybe Feed
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(elementToFeed(element).__fmap__)(RSS1Feed)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readRSS1)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _of_any_kind(document: Document) -> Maybe[Feed]:  #43 (line in Coconut source)
    element = toXMLElement(document.documentRoot)  #44 (line in Coconut source)
    return _coconut_tail_call_of(readAtom(element)  #45 (line in Coconut source)
        .__alt__(readRSS2(element))  #47 (line in Coconut source)
        .__alt__(readRSS1(element))  #48 (line in Coconut source)
        .__alt__)(Just(XMLFeed(element)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_any_kind)  #43 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def parseFeedSource(source: FeedSource) -> Maybe[Feed]:  #53 (line in Coconut source)
    """
    parseFeedSource :: FeedSource s => s -> Maybe Feed
    -- Nothing if it isn't XML; XML that isn't a known kind of feed is an XMLFeed
    """  #57 (line in Coconut source)
    _coconut_case_match_to_0 = (  #58 (line in Coconut source)
        parseLBS(ParseSettings(), source) if (_coconut.isinstance)(source, bytes)  #59 (line in Coconut source)
        else parseText(ParseSettings(), source))  #60 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #62 (line in Coconut source)
    if TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #62 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #62 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #62 (line in Coconut source)
            _coconut_case_match_check_0 = True  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #62 (line in Coconut source)
        return nothing  #62 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #63 (line in Coconut source)
        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #63 (line in Coconut source)
            _coconut_match_set_name_document = _coconut.unmatched  #63 (line in Coconut source)
            document = _coconut.unmatched  #63 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #63 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                _coconut_match_set_name_document = _coconut_match_temp_1[0]  #63 (line in Coconut source)
                _coconut_case_match_check_0 = True  #63 (line in Coconut source)
        if _coconut_case_match_check_0:  #63 (line in Coconut source)
            document = _coconut_match_set_name_document  #63 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
            return _coconut_tail_call_of(_of_any_kind)(document)  #63 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #58 (line in Coconut source)
        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #58 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #58 (line in Coconut source)
                _coconut.match_already_handled()  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #58 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #58 (line in Coconut source)

    raise _coconut_MatchError('match (parseLBS(ParseSettings(), source) if source `isinstance` bytes else parseText(ParseSettings(), source)):', _coconut_case_match_to_0)  #58 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFeedSource)  #53 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def parseFeedString(source: str) -> Maybe[Feed]:  #66 (line in Coconut source)
    """
    parseFeedString :: String -> Maybe Feed
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(parseFeedSource)(source)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFeedString)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def parseFeedFromFile(path: str) -> IO[Maybe[Feed]]:  #73 (line in Coconut source)
    """
    parseFeedFromFile :: FilePath -> IO (Maybe Feed)
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(parseFeedSource)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFeedFromFile)  #73 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "parseFeedFromFile",  #81 (line in Coconut source)
    "parseFeedString",  #82 (line in Coconut source)
    "parseFeedSource",  #83 (line in Coconut source)
    "FeedSource",  #84 (line in Coconut source)
    "readRSS2",  #85 (line in Coconut source)
    "readRSS1",  #86 (line in Coconut source)
    "readAtom"]  #87 (line in Coconut source)
