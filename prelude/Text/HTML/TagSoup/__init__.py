#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40bc65e6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup (the tagsoup package): getting things out of web pages, however broken they
are, as a list of tags.

    tags = parseTags(page)
    [fromAttrib("href", tag) for tag in tags if tag ~== "<a href>"]
    # the addresses of every link
    [innerText(takewhile(tag => tag ~/= "</li>", section)) for section in sections((. ~== "<li class=new>"), tags)]
    # the text of every list item of class new

A page is a str or bytes, and so is everything in its tags. (Bytes are read as UTF-8, which
is also what entities turn into, and bytes that aren't UTF-8 stay as they are.)

Text.HTML.TagSoup.Tree has tags as trees, and Text.HTML.DOM parses a page into a document.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.types import error  #19 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import ParseOptions  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseOptions  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseOptionsEntities  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseOptionsFast  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseTags  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Parser import parseTagsOptions  #20 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import RenderOptions  #28 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import escapeHTML  #28 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderOptions  #28 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderTags  #28 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Render import renderTagsOptions  #28 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Attribute  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Column  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Row  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import Tag  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagClose  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagComment  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagOpen  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagPosition  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagText  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import TagWarning  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import fromAttrib  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import fromTagText  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import innerText  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagClose  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagCloseName  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagComment  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagOpen  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagOpenName  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagPosition  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagText  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import isTagWarning  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import maybeTagText  #35 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Type import maybeTagWarning  #35 (line in Coconut source)
from prelude.Text.StringLike import toString  #60 (line in Coconut source)



_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", 'str', 'bytes', infer_variance=True)  #66 (line in Coconut source)

def canonicalizeTags(tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_0]]) -> T.List[Tag[_coconut_typevar_S_0]]:  #66 (line in Coconut source)
    """
    canonicalizeTags :: StringLike str => [Tag str] -> [Tag str]
    -- the names of tags and attributes in lower case, and those of declarations in upper case
    """  #70 (line in Coconut source)
    return [_canonical(tag) for tag in tags]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(canonicalizeTags)  #66 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", 'str', 'bytes', infer_variance=True)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _canonical(tag: Tag[_coconut_typevar_S_1]) -> Tag[_coconut_typevar_S_1]:  #74 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #78 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #78 (line in Coconut source)
            _coconut_case_attributes_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #78 (line in Coconut source)
            if toString(_coconut_case_name_0).startswith("!"):  #78 (line in Coconut source)
                return TagOpen(_coconut_case_name_0.upper(), _coconut_case_attributes_0)  #79 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #80 (line in Coconut source)
            _coconut_case_name_1 = _coconut_sentinel  #80 (line in Coconut source)
            _coconut_case_attributes_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #80 (line in Coconut source)
            return TagOpen(  #80 (line in Coconut source)
                _coconut_case_name_1.lower(), [(key.lower(), value) for key, value in _coconut_case_attributes_1])  #81 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #83 (line in Coconut source)
            _coconut_case_name_2 = _coconut_sentinel  #83 (line in Coconut source)
            return TagClose(_coconut_case_name_2.lower())  #83 (line in Coconut source)
        return tag  #84 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 tag')  #74 (line in Coconut source)
    def _canonical(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not TYPE_CHECKING:  #74 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)):  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    if _coconut_match_temp_0 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_0[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_0[1]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, TagOpen, 'TagOpen', 2, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                name = _coconut_match_set_name_name  #76 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #76 (line in Coconut source)
                if toString(name).startswith("!"):  #78 (line in Coconut source)

                    return _coconut_tail_call_of(TagOpen)(name.upper(), attributes)  #79 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #80 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_2 or _coconut.isinstance(_coconut_match_temp_2, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #80 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TagOpen, 'TagOpen', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_2 else _coconut_match_temp_2  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_3[1]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #80 (line in Coconut source)
                        _coconut_match_check_0 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, TagOpen, 'TagOpen', 2, ())  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                name = _coconut_match_set_name_name  #80 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #80 (line in Coconut source)

                return _coconut_tail_call_of(TagOpen)(  #80 (line in Coconut source)
                    name.lower(), [(key.lower(), value) for key, value in attributes])  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose)):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_5[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, TagClose, 'TagClose', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                name = _coconut_match_set_name_name  #83 (line in Coconut source)

                return _coconut_tail_call_of(TagClose)(name.lower())  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #84 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_6  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #84 (line in Coconut source)

                return tag  #84 (line in Coconut source)



        if not _coconut_match_check_0:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _canonical[S: (str, bytes)]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #74 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def toTagRep(tag: _coconut.typing.Union[Tag[T.Any], str]) -> Tag[str]:  #87 (line in Coconut source)
        """
    toTagRep :: (TagRep a, StringLike str) => a -> Tag str
    -- a tag, or the one that a str has the HTML of
    """  #87 (line in Coconut source)

        if _coconut.isinstance(tag, str):  #93 (line in Coconut source)
            html = tag  #93 (line in Coconut source)
            _coconut_case_match_to_0 = parseTags(html)  #94 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #95 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut.unmatched  #95 (line in Coconut source)
                _coconut_case_tag_0 = _coconut.unmatched  #95 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #95 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_case_match_to_0[0]  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_0:  #95 (line in Coconut source)
                _coconut_case_tag_0 = _coconut_match_set_name_tag  #95 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [tag]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
                return _coconut_case_tag_0  #95 (line in Coconut source)
            return error(  #96 (line in Coconut source)
                "When using a TagRep it must be exactly one tag, you gave: " + html)  #97 (line in Coconut source)
        return tag.__fmap__(toString)  #99 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 tag', {"tag": '_coconut.typing.Union[Tag[T.Any], str]', "return": 'Tag[str]'})  #87 (line in Coconut source)
    def toTagRep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    toTagRep :: (TagRep a, StringLike str) => a -> Tag str
    -- a tag, or the one that a str has the HTML of
    """  #87 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, str):  #93 (line in Coconut source)
                    _coconut_match_temp_8 = (_coconut_match_temp_7,) if str is _coconut.str else _coconut_match_fields(_coconut_match_temp_7, str, 'str', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_8[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                html = _coconut_match_set_name_html  #93 (line in Coconut source)

                _coconut_case_match_to_0 = parseTags(html)  #94 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
                if TYPE_CHECKING:  #95 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #95 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut.unmatched  #95 (line in Coconut source)
                    tag = _coconut.unmatched  #95 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1):  #95 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_case_match_to_0[0]  #95 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_case_match_check_0:  #95 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #95 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [tag]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
                    return tag  #95 (line in Coconut source)
                return _coconut_tail_call_of(error)(  #96 (line in Coconut source)
                    "When using a TagRep it must be exactly one tag, you gave: " + html)  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #99 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_9  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #99 (line in Coconut source)

                return _coconut_tail_call_of(tag.__fmap__)(toString)  #99 (line in Coconut source)



        if _coconut_match_check_1 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toTagRep', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




if TYPE_CHECKING:  #102 (line in Coconut source)
    def _matches(tag: Tag[str], wanted: Tag[str]) -> bool:  #102 (line in Coconut source)
        """Whether a tag has what's in another one, in which anything that's empty stands for whatever's there."""  #102 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TagPosition, 'TagPosition', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen) and _coconut.isinstance(wanted, TagOpen):  #105 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #105 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #105 (line in Coconut source)
            _coconut_case_wanted_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(wanted))[0]  #105 (line in Coconut source)
            wanted_attributes = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(wanted))[1]  #105 (line in Coconut source)
            return _coconut_case_wanted_0 in ("", name) and all(  #106 (line in Coconut source)
                (any((key in ("", k) and value in ("", v) for k, v in attributes))  #107 (line in Coconut source)
                for key, value in wanted_attributes))  #108 (line in Coconut source)
        if _coconut.isinstance(tag, TagPosition):  #110 (line in Coconut source)
            _coconut_case_wanted_1 = _coconut_sentinel  #110 (line in Coconut source)
            _coconut_case_tag_1 = tag  #110 (line in Coconut source)
            return _coconut_case_tag_1 == _coconut_case_wanted_1  #110 (line in Coconut source)
        _coconut_case_tag_2 = _coconut_case_wanted_2 = _coconut_sentinel  #111 (line in Coconut source)
        return type(_coconut_case_tag_2) is type(_coconut_case_wanted_2) and _coconut_case_wanted_2[0] in ("", _coconut_case_tag_2[0])  #111 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_match_params('0 tag, wanted', {"tag": 'Tag[str]', "wanted": 'Tag[str]', "return": 'bool'})  #102 (line in Coconut source)
    def _matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """Whether a tag has what's in another one, in which anything that's empty stands for whatever's there."""  #102 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_2:  #105 (line in Coconut source)
            if _coconut_match_args_len == 2:  #105 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #105 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))) and (_coconut.isinstance(_coconut_match_temp_11, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen))):  #105 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #105 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_12[1]  #105 (line in Coconut source)
                        _coconut_match_set_name_wanted = _coconut_match_temp_13[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_wanted_attributes = _coconut_match_temp_13[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_2 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #105 (line in Coconut source)
                        _coconut_match_check_2 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, TagOpen, 'TagOpen', 2, ())  #105 (line in Coconut source)
            if _coconut_match_check_2:  #105 (line in Coconut source)
                name = _coconut_match_set_name_name  #105 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #105 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #105 (line in Coconut source)
                wanted_attributes = _coconut_match_set_name_wanted_attributes  #105 (line in Coconut source)

                return wanted in ("", name) and all(  #106 (line in Coconut source)
                    (any((key in ("", k) and value in ("", v) for k, v in attributes))  #107 (line in Coconut source)
                    for key, value in wanted_attributes))  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #110 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, TagPosition if TYPE_CHECKING or _coconut_type(TagPosition) is _coconut_type else _coconut_checkable(TagPosition)):  #110 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_match_temp_14  #110 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, TagPosition, 'TagPosition', 2)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_15  #110 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_2 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #110 (line in Coconut source)
                        _coconut_match_check_2 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, TagPosition, 'TagPosition', 2, ())  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #110 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #110 (line in Coconut source)

                return tag == wanted  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("wanted" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #111 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("wanted")  #111 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_17  #111 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_18  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #111 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #111 (line in Coconut source)

                return type(tag) is type(wanted) and wanted[0] in ("", tag[0])  #111 (line in Coconut source)



        if not _coconut_match_check_2:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _matches', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #102 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _coconut_op_U7e_U3d_U3d(tag: Tag[T.Any], wanted: _coconut.typing.Union[Tag[T.Any], str]) -> bool:  #114 (line in Coconut source)
    """
    (~==) :: (StringLike str, TagRep t) => Tag str -> t -> Bool
    -- whether a tag is like another one, or the HTML of one, which only has
    --  to say what's wanted: tag ~== "<a>" for any link, tag ~== "<a href>"
    --  for one with an address, tag ~== '<p class="x">', tag ~== "</p>", or
    --  tag ~== TagText("") for any text
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(_matches)(toTagRep(tag), toTagRep(wanted))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U3d_U3d)  #114 (line in Coconut source)


def _coconut_op_U7e_U2f_U3d(tag: Tag[T.Any], wanted: _coconut.typing.Union[Tag[T.Any], str]) -> bool:  #125 (line in Coconut source)
    """
    (~/=) :: (StringLike str, TagRep t) => Tag str -> t -> Bool
    """  #128 (line in Coconut source)
    return not ((_coconut_op_U7e_U3d_U3d)(tag, wanted))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U2f_U3d)  #125 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #132 (line in Coconut source)

def sections(check: _coconut.typing.Callable[[_coconut_typevar_A_0], bool], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> T.List[_coconut.typing.Sequence[_coconut_typevar_A_0]]:  #132 (line in Coconut source)
    """
    sections :: (a -> Bool) -> [a] -> [[a]]
    -- what there is from each one that passes the check to the end:
    --  sections((.=="c"), "abcbcde") == ["cbcde", "cde"]
    """  #137 (line in Coconut source)
    return [xs[i:] for i, x in enumerate(xs) if check(x)]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sections)  #132 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #141 (line in Coconut source)

def partitions(check: _coconut.typing.Callable[[_coconut_typevar_A_1], bool], xs: _coconut.typing.Sequence[_coconut_typevar_A_1]) -> T.List[_coconut.typing.Sequence[_coconut_typevar_A_1]]:  #141 (line in Coconut source)
    """
    partitions :: (a -> Bool) -> [a] -> [[a]]
    -- what there is from each one that passes the check to the next:
    --  partitions((.=="c"), "abcbcde") == ["cb", "cde"]
    """  #146 (line in Coconut source)
    begins = [i for i, x in enumerate(xs) if check(x)]  #147 (line in Coconut source)
    return [xs[begin:end] for begin, end in zip(begins, [*begins[1:], len(xs)])]  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitions)  #141 (line in Coconut source)


__all__ = [  #151 (line in Coconut source)
    "ParseOptions",  #152 (line in Coconut source)
    "parseOptions",  #153 (line in Coconut source)
    "parseOptionsEntities",  #154 (line in Coconut source)
    "parseOptionsFast",  #155 (line in Coconut source)
    "parseTags",  #156 (line in Coconut source)
    "parseTagsOptions",  #157 (line in Coconut source)
    "RenderOptions",  #158 (line in Coconut source)
    "escapeHTML",  #159 (line in Coconut source)
    "renderOptions",  #160 (line in Coconut source)
    "renderTags",  #161 (line in Coconut source)
    "renderTagsOptions",  #162 (line in Coconut source)
    "Attribute",  #163 (line in Coconut source)
    "Column",  #164 (line in Coconut source)
    "Row",  #165 (line in Coconut source)
    "Tag",  #166 (line in Coconut source)
    "TagClose",  #167 (line in Coconut source)
    "TagComment",  #168 (line in Coconut source)
    "TagOpen",  #169 (line in Coconut source)
    "TagPosition",  #170 (line in Coconut source)
    "TagText",  #171 (line in Coconut source)
    "TagWarning",  #172 (line in Coconut source)
    "fromAttrib",  #173 (line in Coconut source)
    "fromTagText",  #174 (line in Coconut source)
    "innerText",  #175 (line in Coconut source)
    "isTagClose",  #176 (line in Coconut source)
    "isTagCloseName",  #177 (line in Coconut source)
    "isTagComment",  #178 (line in Coconut source)
    "isTagOpen",  #179 (line in Coconut source)
    "isTagOpenName",  #180 (line in Coconut source)
    "isTagPosition",  #181 (line in Coconut source)
    "isTagText",  #182 (line in Coconut source)
    "isTagWarning",  #183 (line in Coconut source)
    "maybeTagText",  #184 (line in Coconut source)
    "maybeTagWarning",  #185 (line in Coconut source)
    "canonicalizeTags",  #186 (line in Coconut source)
    "toTagRep",  #187 (line in Coconut source)
    "sections",  #188 (line in Coconut source)
    "partitions", "_coconut_op_U7e_U3d_U3d", "_coconut_op_U7e_U2f_U3d"]  #189 (line in Coconut source)
