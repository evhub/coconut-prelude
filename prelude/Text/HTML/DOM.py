#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd25c1c6b

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Text/HTML/DOM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.DOM (the html-conduit package): HTML, whether or not it's valid, as
Text.XML's documents, that Text.XML.Cursor can look for things in.

    page = fromDocument(parseLBS(unIO(readFile("page.html"))))
    page |> descendant >=> element("a") >=> attribute("href")    # where its links go

    renderText(RenderSettings(), parseLT("<p>Cats &amp; dogs<br>Mice"))
    # '...<p>Cats &amp; dogs<br/>Mice</p>'

What isn't closed ends where what it's in does, elements that are never
closed, such as br, end where they begin, and end tags that don't end anything
are left out, as are the doctype and processing instructions. If there's more
than one element at the top, they're put in an html one. Names are as they're
written, so that in <A></a>, there's an element whose name is A.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import codecs as _codecs  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

import prelude.Text.XML.Unresolved as _U  #21 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
import prelude.Data.ByteString as _B  #25 (line in Coconut source)
from prelude.Data.Conduit import Conduit  #26 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #26 (line in Coconut source)
from prelude.Data.Conduit import fuse  #26 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #27 (line in Coconut source)
from prelude.Data.XML.Types import Content  #28 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #28 (line in Coconut source)
from prelude.Data.XML.Types import Event  #28 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #28 (line in Coconut source)
from prelude.Data.XML.Types import EventComment  #28 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #28 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #28 (line in Coconut source)
from prelude.Text.HTML.TagStream import Comment  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import TagClose  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import TagOpen  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import Text  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import Token  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import _tokenize  #37 (line in Coconut source)
from prelude.Text.HTML.TagStream import tokenStream  #37 (line in Coconut source)
from prelude.Text.XML import Document  #46 (line in Coconut source)
from prelude.Text.XML import NodeElement  #46 (line in Coconut source)
from prelude.Text.XML import _resolved  #46 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _name  #47 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _transduce  #47 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import _stepping  #48 (line in Coconut source)


_void = {  #51 (line in Coconut source)
    "area",  #52 (line in Coconut source)
    "base",  #53 (line in Coconut source)
    "br",  #54 (line in Coconut source)
    "col",  #55 (line in Coconut source)
    "command",  #56 (line in Coconut source)
    "embed",  #57 (line in Coconut source)
    "hr",  #58 (line in Coconut source)
    "img",  #59 (line in Coconut source)
    "input",  #60 (line in Coconut source)
    "keygen",  #61 (line in Coconut source)
    "link",  #62 (line in Coconut source)
    "meta",  #63 (line in Coconut source)
    "param",  #64 (line in Coconut source)
    "source",  #65 (line in Coconut source)
    "track", "wbr",}  #66 (line in Coconut source)

# Which elements are open is a linked list of their names, last first: (name, outer), or ().
if TYPE_CHECKING:  #70 (line in Coconut source)
    _Open = _coconut.TypeAliasType("_Open", 'T.Any')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _Open = _coconut_type_alias('_Open', 'T.Any', _coconut.globals())  #70 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def _events_of(open: _Open, token: _coconut.typing.Optional[Token]) -> (_coconut.typing.Tuple[_Open, T.List[Event]]):  #73 (line in Coconut source)
        """The events that a token (or None at the end) is, and what's open then."""  #73 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagOpen, 'TagOpen', 3)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Text, 'Text', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Comment, 'Comment', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        if _coconut.isinstance(token, TagOpen):  #76 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(TagOpen)(token)[0]  #76 (line in Coconut source)
            if _coconut_case_name_0.startswith("?"):  #76 (line in Coconut source)
                return (open, [])  #76 (line in Coconut source)
        if _coconut.isinstance(token, TagOpen):  #77 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(TagOpen)(token)[0]  #77 (line in Coconut source)
            attributes = _coconut.fields_of(TagOpen)(token)[1]  #77 (line in Coconut source)
            closed = _coconut.fields_of(TagOpen)(token)[2]  #77 (line in Coconut source)
            element = _name(_coconut_case_name_1, None, None)  #78 (line in Coconut source)
            contents: T.List[(_coconut.typing.Tuple[T.Any, T.List[Content]])] = [  #79 (line in Coconut source)
                (_name(key, None, None), [ContentText(value),]) for key, value in attributes.items()]  #80 (line in Coconut source)
            begin = EventBeginElement(element, contents)  #82 (line in Coconut source)
            return (  #83 (line in Coconut source)
                (open, [begin, EventEndElement(element)])  #84 (line in Coconut source)
                if closed or _coconut_case_name_1.lower() in _void  #85 (line in Coconut source)
                else ((_coconut_case_name_1, open), [begin,]))  #86 (line in Coconut source)
        if _coconut.isinstance(token, TagClose):  #90 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(TagClose)(token)[0]  #90 (line in Coconut source)
            if _coconut_case_name_2.lower() in map(str.lower, _names(open)):  #90 (line in Coconut source)
                return _closed(open, _coconut_case_name_2.lower(), [])  #91 (line in Coconut source)
        if _coconut.isinstance(token, Text):  #92 (line in Coconut source)
            _coconut_case_open_0 = _coconut_sentinel  #92 (line in Coconut source)
            _coconut_case_text_0 = _coconut.fields_of(Text)(token)[0]  #92 (line in Coconut source)
            return (_coconut_case_open_0, [EventContent(ContentText(_coconut_case_text_0)),])  #92 (line in Coconut source)
        if _coconut.isinstance(token, Comment):  #93 (line in Coconut source)
            _coconut_case_open_1 = _coconut_sentinel  #93 (line in Coconut source)
            _coconut_case_text_1 = _coconut.fields_of(Comment)(token)[0]  #93 (line in Coconut source)
            return (_coconut_case_open_1, [EventComment(_coconut_case_text_1),])  #93 (line in Coconut source)
        if token is None:  #94 (line in Coconut source)
            return _closed(open, None, [])  #94 (line in Coconut source)
        return (open, [])  #95 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('2 open, token', {"open": '_Open', "token": '_coconut.typing.Optional[Token]', "return": '(_coconut.typing.Tuple[_Open, T.List[Event]])'})  #74 (line in Coconut source)
    def _events_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """The events that a token (or None at the end) is, and what's open then."""  #73 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TagOpen):  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TagOpen, 'TagOpen', 3)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                open = _coconut_match_set_name_open  #76 (line in Coconut source)
                name = _coconut_match_set_name_name  #76 (line in Coconut source)
                if name.startswith("?"):  #76 (line in Coconut source)

                    return (open, [])  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TagOpen):  #77 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TagOpen, 'TagOpen', 3)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #77 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #77 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_3[1]  #77 (line in Coconut source)
                        _coconut_match_set_name_closed = _coconut_match_temp_3[2]  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                open = _coconut_match_set_name_open  #77 (line in Coconut source)
                name = _coconut_match_set_name_name  #77 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #77 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #77 (line in Coconut source)

                element = _name(name, None, None)  #78 (line in Coconut source)
                contents: T.List[(_coconut.typing.Tuple[T.Any, T.List[Content]])] = [  #79 (line in Coconut source)
                    (_name(key, None, None), [ContentText(value),]) for key, value in attributes.items()]  #80 (line in Coconut source)
                begin = EventBeginElement(element, contents)  #82 (line in Coconut source)
                return ((open, [begin, EventEndElement(element)])  #84 (line in Coconut source)
                    if closed or name.lower() in _void  #85 (line in Coconut source)
                    else ((name, open), [begin,]))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TagClose):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                open = _coconut_match_set_name_open  #88 (line in Coconut source)
                name = _coconut_match_set_name_name  #88 (line in Coconut source)
                if name.lower() in map(str.lower, _names(open)):  #90 (line in Coconut source)

                    return _coconut_tail_call_of(_closed)(open, name.lower(), [])  #91 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Text):  #92 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Text, 'Text', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                open = _coconut_match_set_name_open  #92 (line in Coconut source)
                text = _coconut_match_set_name_text  #92 (line in Coconut source)

                return (open, [EventContent(ContentText(text)),])  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Comment):  #93 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Comment, 'Comment', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_9[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                open = _coconut_match_set_name_open  #93 (line in Coconut source)
                text = _coconut_match_set_name_text  #93 (line in Coconut source)

                return (open, [EventComment(text),])  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                if _coconut_match_args[1] is None:  #94 (line in Coconut source)
                    _coconut_match_set_name_open = _coconut_match_args[0]  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                open = _coconut_match_set_name_open  #94 (line in Coconut source)

                return _coconut_tail_call_of(_closed)(open, None, [])  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("open" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_open = _coconut_match_args[0]  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                open = _coconut_match_set_name_open  #95 (line in Coconut source)

                return (open, [])  #95 (line in Coconut source)



        if _coconut_match_check_0 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _events_of:', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




@_coconut_tco  #98 (line in Coconut source)
def _names(open: _Open) -> _coconut.typing.Iterable[str]:  #98 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda cell: cell or None, open)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #98 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def _closed(open: _Open, name: _coconut.typing.Optional[str], events: T.List[Event]) -> (_coconut.typing.Tuple[_Open, T.List[Event]]):  #101 (line in Coconut source)
        """After the innermost elements end, through the one with a name, or else all of them."""  #101 (line in Coconut source)

        if _coconut.isinstance(open, _coconut.abc.Sequence) and not _coconut.isinstance(open, (_coconut.str, _coconut.bytes)) and _coconut.len(open) == 2:  #104 (line in Coconut source)
            innermost = open[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            outer = open[1]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            ended: T.List[Event] = [*events, EventEndElement(_name(innermost, None, None))]  #105 (line in Coconut source)
            return (  #106 (line in Coconut source)
                (outer, ended)  #107 (line in Coconut source)
                if innermost.lower() == name  #108 (line in Coconut source)
                else _closed(outer, name, ended))  #109 (line in Coconut source)
        return (open, events)  #111 (line in Coconut source)


# Events:


#: eventConduitText :: Monad m => ConduitT Text Event m ()
else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('0 open, name, events', {"open": '_Open', "name": '_coconut.typing.Optional[str]', "events": 'T.List[Event]', "return": '(_coconut.typing.Tuple[_Open, T.List[Event]])'})  #102 (line in Coconut source)
    def _closed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """After the innermost elements end, through the one with a name, or else all of them."""  #101 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #101 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #101 (line in Coconut source)
        while True:  #101 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #101 (line in Coconut source)
            if not _coconut_match_check_1:  #104 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("events" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #104 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("events")  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #104 (line in Coconut source)
                        _coconut_match_set_name_innermost = _coconut_match_temp_10[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_outer = _coconut_match_temp_10[1]  #104 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11  #104 (line in Coconut source)
                        _coconut_match_set_name_events = _coconut_match_temp_12  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                if _coconut_match_check_1:  #104 (line in Coconut source)
                    innermost = _coconut_match_set_name_innermost  #104 (line in Coconut source)
                    outer = _coconut_match_set_name_outer  #104 (line in Coconut source)
                    name = _coconut_match_set_name_name  #104 (line in Coconut source)
                    events = _coconut_match_set_name_events  #104 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _closed:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    ended: T.List[Event] = [*events, EventEndElement(_name(innermost, None, None))]  #105 (line in Coconut source)
                    if innermost.lower() == name:  #108 (line in Coconut source)
                        return (outer, ended)  #108 (line in Coconut source)
                    try:  #109 (line in Coconut source)
                        _coconut_tre_check_0 = _closed is _coconut_recursive_func_0  #109 (line in Coconut source)
                    except _coconut.NameError:  #109 (line in Coconut source)
                        _coconut_tre_check_0 = False  #109 (line in Coconut source)
                    if _coconut_tre_check_0:  #109 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(outer, name, ended)  #106 (line in Coconut source)
                        continue  #106 (line in Coconut source)
                    else:  #109 (line in Coconut source)
                        return _coconut_tail_call_of(_closed)(outer, name, ended)  #109 (line in Coconut source)


            if not _coconut_match_check_1:  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("open" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("events" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                    _coconut_match_set_name_open = _coconut_match_args[0]  #111 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("events")  #111 (line in Coconut source)
                    _coconut_match_set_name_events = _coconut_match_temp_13  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_1 = True  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)
                    open = _coconut_match_set_name_open  #111 (line in Coconut source)
                    events = _coconut_match_set_name_events  #111 (line in Coconut source)

                    return (open, events)  #111 (line in Coconut source)







            if _coconut_match_check_1 is False:  #101 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _closed:', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)
            return None  #101 (line in Coconut source)

    _coconut_recursive_func_0 = _closed  #101 (line in Coconut source)



eventConduitText: Conduit[str, Event] = fuse(tokenStream, _stepping(_events_of, ()))  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


def _decode_step(decoder: _codecs.IncrementalDecoder, chunk: _coconut.typing.Optional[bytes]) -> (_coconut.typing.Tuple[_codecs.IncrementalDecoder, T.List[str]]):  #121 (line in Coconut source)
    _coconut_where_text_0 = decoder.decode(chunk or b"", chunk is None)  #123 (line in Coconut source)


    return (decoder, [_coconut_where_text_0,] if _coconut_where_text_0 else [])  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_step)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _utf8() -> _codecs.IncrementalDecoder:  #126 (line in Coconut source)
    return _coconut_tail_call_of(_codecs.getincrementaldecoder("utf-8-sig"))(  #126 (line in Coconut source)
        "replace")  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utf8)  #126 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def eventConduit() -> Conduit[bytes, Event]:  #131 (line in Coconut source)
    """
    eventConduit :: Monad m => ConduitT ByteString Event m ()
    -- from UTF-8 (a decoder remembers what it has read, so each use needs one of its own)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_stepping(_decode_step, _utf8()), eventConduitText)  #136 (line in Coconut source)


# Documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventConduit)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _document(chunks: _coconut.typing.Iterable[str]) -> Document:  #142 (line in Coconut source)
    events = _transduce(_events_of, (), _transduce(_tokenize, "", chunks))  #143 (line in Coconut source)
    html = _name("html", None, None)  #144 (line in Coconut source)
    document = _resolved(_U._document_of(  #145 (line in Coconut source)
        ((nothing, event)  #146 (line in Coconut source)
        for event in (_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [EventBeginElement(html, []),], _coconut_eager_thunk(lambda: events), lambda: [EventEndElement(html),])))))))  #147 (line in Coconut source)
    elements = [  #149 (line in Coconut source)
        node.element  #150 (line in Coconut source)
        for node in document.documentRoot.elementNodes  #151 (line in Coconut source)
        if (isinstance)(node, NodeElement)]  #152 (line in Coconut source)
    if len(elements) == 1:  #155 (line in Coconut source)
        return _coconut_tail_call_of(document._replace)(documentRoot=elements[0])  #155 (line in Coconut source)
    return document  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document)  #142 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def parseLT(html: str) -> Document:  #159 (line in Coconut source)
    """
    parseLT :: Text -> Document
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_document)([html,])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLT)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def parseSTChunks(chunks: _coconut.typing.Iterable[str]) -> Document:  #166 (line in Coconut source)
    """
    parseSTChunks :: [Text] -> Document
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_document)(chunks)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSTChunks)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def parseLBS(html: bytes) -> Document:  #173 (line in Coconut source)
    """
    parseLBS :: ByteString -> Document
    -- from UTF-8
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(parseBSChunks)([html,])  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def parseBSChunks(chunks: _coconut.typing.Iterable[bytes]) -> Document:  #181 (line in Coconut source)
    """
    parseBSChunks :: [ByteString] -> Document
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_document)(_transduce(_decode_step, _utf8(), chunks))  #185 (line in Coconut source)


#: sinkDocText :: MonadThrow m => ConduitT Text o m Document
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBSChunks)  #181 (line in Coconut source)


sinkDocText: ConduitT[str, T.Any, Document] = fmap(parseSTChunks, sinkList)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)

#: sinkDoc :: MonadThrow m => ConduitT ByteString o m Document
sinkDoc: ConduitT[bytes, T.Any, Document] = fmap(parseBSChunks, sinkList)  #192 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def readFile(path: str) -> IO[Document]:  #195 (line in Coconut source)
    """
    readFile :: FilePath -> IO Document
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(parseLBS, _B.readFile(path))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #195 (line in Coconut source)


__all__ = [  #202 (line in Coconut source)
    "eventConduitText",  #203 (line in Coconut source)
    "eventConduit",  #204 (line in Coconut source)
    "parseLT",  #205 (line in Coconut source)
    "parseSTChunks",  #206 (line in Coconut source)
    "parseLBS",  #207 (line in Coconut source)
    "parseBSChunks",  #208 (line in Coconut source)
    "sinkDocText",  #209 (line in Coconut source)
    "sinkDoc",  #210 (line in Coconut source)
    "readFile"]  #211 (line in Coconut source)
