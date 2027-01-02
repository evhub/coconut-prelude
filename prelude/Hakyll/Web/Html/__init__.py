#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85964ec3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Hakyll/Web/Html/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Html (the hakyll package): changing HTML that's text.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import removeWinPathSeparator  #9 (line in Coconut source)
from prelude.Network.URI import escapeURIString  #10 (line in Coconut source)
from prelude.Network.URI import isUnreserved  #10 (line in Coconut source)
from prelude.System.FilePath import joinPath  #11 (line in Coconut source)
from prelude.System.FilePath import splitPath  #11 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #11 (line in Coconut source)
from prelude.Text.HTML.TagSoup import ParseOptions  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import parseTagsOptions  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import RenderOptions  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import renderTagsOptions  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import Tag  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagClose  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagOpen  #12 (line in Coconut source)
from prelude.Text.HTML.TagSoup import TagText  #12 (line in Coconut source)

_MINIMIZED = frozenset(  #23 (line in Coconut source)
    ["area", "br", "col", "embed", "hr", "img", "input", "meta", "link", "param"])  #24 (line in Coconut source)

# (entities stay as they are, so that only what's meant to change does)
_PARSING = ParseOptions(  #28 (line in Coconut source)
    optEntityData=lambda name, ended: [TagText("&" + name + (";" if ended else "")),],  #29 (line in Coconut source)
    optEntityAttrib=lambda name, ended: ("&" + name + (";" if ended else ""), []))  #30 (line in Coconut source)

_RENDERING = RenderOptions(  #33 (line in Coconut source)
    optEscape=ident,  #34 (line in Coconut source)
    optMinimize=lambda name: name.lower() in _MINIMIZED,  #35 (line in Coconut source)
    optRawTag=lambda name: name.lower() in ("script", "style"))  #36 (line in Coconut source)


@_coconut_tco  #40 (line in Coconut source)
def withTags(func: _coconut.typing.Callable[[Tag[str]], Tag[str]], html: str) -> str:  #40 (line in Coconut source)
    """
    withTags :: (Tag String -> Tag String) -> String -> String
    -- HTML with each of its tags changed
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(withTagList)(lambda tags: [func(tag) for tag in tags], html)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTags)  #40 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def withTagList(func: _coconut.typing.Callable[[T.List[Tag[str]]], _coconut.typing.Sequence[Tag[str]]], html: str) -> str:  #48 (line in Coconut source)
    """
    withTagList :: ([Tag String] -> [Tag String]) -> String -> String
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(renderTagsOptions)(_RENDERING, func(parseTagsOptions(_PARSING, html)))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTagList)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def withTagListM(func: _coconut.typing.Callable[[T.List[Tag[str]]], T.Any], html: str) -> T.Any:  #55 (line in Coconut source)
    """
    withTagListM :: Monad m => ([Tag String] -> m [Tag String]) -> String -> m String
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(renderTagsOptions, _RENDERING), func(parseTagsOptions(_PARSING, html)))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTagListM)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def demoteHeaders(html: str) -> str:  #62 (line in Coconut source)
    """
    demoteHeaders :: String -> String
    -- with an h2 for each h1, and so on
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(demoteHeadersBy)(1, html)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demoteHeaders)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def demoteHeadersBy(amount: int, html: str) -> str:  #70 (line in Coconut source)
    """
    demoteHeadersBy :: Int -> String -> String
    """  #73 (line in Coconut source)
    if amount >= 1:  #74 (line in Coconut source)
        return _coconut_tail_call_of(withTags)(_coconut_partial(_demoted, amount), html)  #74 (line in Coconut source)
    return html  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(demoteHeadersBy)  #70 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def _demoted(amount: int, tag: Tag[str]) -> Tag[str]:  #77 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        if _coconut.isinstance(tag, TagOpen):  #79 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[0]  #79 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(TagOpen)(tag))[1]  #79 (line in Coconut source)
            return TagOpen(  #79 (line in Coconut source)
                _demoted_name(amount, _coconut_case_name_0), attributes)  #80 (line in Coconut source)
        if _coconut.isinstance(tag, TagClose):  #82 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(TagClose)(tag))[0]  #82 (line in Coconut source)
            return TagClose(_demoted_name(amount, _coconut_case_name_1))  #82 (line in Coconut source)
        return tag  #83 (line in Coconut source)


else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('0 amount, tag', {"amount": 'int', "tag": 'Tag[str]', "return": 'Tag[str]'})  #77 (line in Coconut source)
    def _demoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("amount" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TagOpen if TYPE_CHECKING or _coconut_type(TagOpen) is _coconut_type else _coconut_checkable(TagOpen)):  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TagOpen, 'TagOpen', 2)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_1[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #79 (line in Coconut source)
                        _coconut_match_check_0 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TagOpen, 'TagOpen', 2, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #79 (line in Coconut source)

                return _coconut_tail_call_of(TagOpen)(  #79 (line in Coconut source)
                    _demoted_name(amount, name), attributes)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("amount" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                _coconut_match_set_name_amount = _coconut_match_args[0]  #82 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, TagClose if TYPE_CHECKING or _coconut_type(TagClose) is _coconut_type else _coconut_checkable(TagClose)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, TagClose, 'TagClose', 1)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, TagClose, 'TagClose', 1, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                amount = _coconut_match_set_name_amount  #82 (line in Coconut source)
                name = _coconut_match_set_name_name  #82 (line in Coconut source)

                return _coconut_tail_call_of(TagClose)(_demoted_name(amount, name))  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #83 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_4  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #83 (line in Coconut source)

                return tag  #83 (line in Coconut source)



        if not _coconut_match_check_0:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _demoted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #77 (line in Coconut source)




def _demoted_name(amount: int, name: str) -> str:  #86 (line in Coconut source)
    return f"h{min(6, int(name[1]) + amount)}" if _re.fullmatch("h[0-9]", name) else name  #87 (line in Coconut source)


# The images of a srcset attribute: a URL, and what size it's for

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_demoted_name)  #86 (line in Coconut source)


_CANDIDATE = _re.compile(  #92 (line in Coconut source)
    r"\s*([^\s,]+)(?:\s+(\d+w|-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?x))?\s*")  #93 (line in Coconut source)


def _srcset(value: str) -> _coconut.typing.Optional[T.List[(_coconut.typing.Tuple[str, _coconut.typing.Optional[str]])]]:  #97 (line in Coconut source)
    """The images of a srcset, or None if it isn't one."""  #98 (line in Coconut source)
    found = [_CANDIDATE.fullmatch(part) for part in value.split(",")]  #99 (line in Coconut source)
    return [(image[1], image[2]) for image in found if image] if all(found) else None  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_srcset)  #97 (line in Coconut source)


def _with_srcset(func: _coconut.typing.Callable[[str], str], value: str) -> str:  #103 (line in Coconut source)
    images = _srcset(value)  #104 (line in Coconut source)
    return value if images is None else ", ".join(  #105 (line in Coconut source)
        [" ".join([func(url), size] if size else [func(url),]) for url, size in images])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_srcset)  #103 (line in Coconut source)


def _is_url_attribute(name: str) -> bool:  #110 (line in Coconut source)
    return name in ("src", "href", "data", "poster")  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_url_attribute)  #110 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    def _urls_of(attribute: (_coconut.typing.Tuple[str, str])) -> _coconut.typing.Sequence[str]:  #113 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #113 (line in Coconut source)
            if _coconut.isinstance(attribute, _coconut.tuple) and _coconut.len(attribute) == 2:  #113 (line in Coconut source)
                pass  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(attribute, attribute if not _coconut.isinstance(attribute, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #113 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #115 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and _coconut.len(attribute) == 2 and _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_item_0 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
            assert _coconut_case_item_0 == "srcset"  #115 (line in Coconut source)
            _coconut_case_value_0 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
            return [url for url, _ in ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (_srcset(_coconut_case_value_0),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(_srcset(_coconut_case_value_0)))]  #115 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #116 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and _coconut.len(attribute) == 2:  #116 (line in Coconut source)
            name = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            _coconut_case_value_1 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            return [_coconut_case_value_1,] if _is_url_attribute(name) else []  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_match_params('1 attribute', {"attribute": '(_coconut.typing.Tuple[str, str])', "return": '_coconut.typing.Sequence[str]'})  #113 (line in Coconut source)
    def _urls_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[0] == "srcset"):  #115 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    value = _coconut_match_set_name_value  #115 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(("srcset", value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return [url for url, _ in ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (_srcset(value),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(_srcset(value)))]  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2):  #116 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_6[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_6[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
                if _coconut_match_check_1:  #116 (line in Coconut source)
                    name = _coconut_match_set_name_name  #116 (line in Coconut source)
                    value = _coconut_match_set_name_value  #116 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return [value,] if _is_url_attribute(name) else []  #116 (line in Coconut source)



        if _coconut_match_check_1 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _urls_of', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




def getUrls(tags: _coconut.typing.Iterable[Tag[str]]) -> T.List[str]:  #119 (line in Coconut source)
    """
    getUrls :: [Tag String] -> [String]
    -- every link and source
    """  #123 (line in Coconut source)
    return [  #124 (line in Coconut source)
        url  #125 (line in Coconut source)
        for tag in tags if (isinstance)(tag, TagOpen)  #126 (line in Coconut source)
        for attribute in tag.attributes  #127 (line in Coconut source)
        for url in _urls_of(attribute)]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUrls)  #119 (line in Coconut source)


if TYPE_CHECKING:  #132 (line in Coconut source)
    def _with_attribute(func: _coconut.typing.Callable[[str], str], attribute: (_coconut.typing.Tuple[str, str])) -> (_coconut.typing.Tuple[str, str]):  #132 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #132 (line in Coconut source)
            if _coconut.isinstance(attribute, _coconut.tuple) and _coconut.len(attribute) == 2:  #132 (line in Coconut source)
                pass  #132 (line in Coconut source)
            else:  #132 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(attribute, attribute if not _coconut.isinstance(attribute, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #132 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #134 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and _coconut.len(attribute) == 2 and _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_item_1 = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            assert _coconut_case_item_1 == "srcset"  #134 (line in Coconut source)
            _coconut_case_value_2 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            return ("srcset", _with_srcset(func, _coconut_case_value_2))  #134 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #135 (line in Coconut source)
        if _coconut.isinstance(attribute, _coconut.abc.Sequence) and _coconut.len(attribute) == 2:  #135 (line in Coconut source)
            name = attribute[0]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            _coconut_case_value_3 = attribute[1]  # pyright: ignore[reportGeneralTypeIssues]  #135 (line in Coconut source)
            return (name, func(_coconut_case_value_3) if _is_url_attribute(name) else _coconut_case_value_3)  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    @_coconut_match_params('2 func, attribute', {"func": '_coconut.typing.Callable[[str], str]', "attribute": '(_coconut.typing.Tuple[str, str])', "return": '(_coconut.typing.Tuple[str, str])'})  #132 (line in Coconut source)
    def _with_attribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        if not _coconut_match_check_2:  #134 (line in Coconut source)
            if not TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #134 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #134 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #134 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #134 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_7[0] == "srcset"):  #134 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7[1]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
                if _coconut_match_check_2:  #134 (line in Coconut source)
                    func = _coconut_match_set_name_func  #134 (line in Coconut source)
                    value = _coconut_match_set_name_value  #134 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #134 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, ("srcset", value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                    return ("srcset", _with_srcset(func, value))  #134 (line in Coconut source)

        if not _coconut_match_check_2:  #135 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #135 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #135 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #135 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #135 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #135 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_8[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_8[1]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_2 = True  #135 (line in Coconut source)
                if _coconut_match_check_2:  #135 (line in Coconut source)
                    func = _coconut_match_set_name_func  #135 (line in Coconut source)
                    name = _coconut_match_set_name_name  #135 (line in Coconut source)
                    value = _coconut_match_set_name_value  #135 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #135 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(func, (name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #135 (line in Coconut source)

                    return (name, func(value) if _is_url_attribute(name) else value)  #135 (line in Coconut source)



        if _coconut_match_check_2 is False:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_attribute', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




@_coconut_tco  #138 (line in Coconut source)
def withUrls(func: _coconut.typing.Callable[[str], str], html: str) -> str:  #138 (line in Coconut source)
    """
    withUrls :: (String -> String) -> String -> String
    -- HTML with each of its links and sources changed
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(withTags)(  #143 (line in Coconut source)
        lambda tag: TagOpen(tag.name, [*map(_coconut_partial(_with_attribute, func), tag.attributes),]) if  #144 (line in Coconut source)
        (isinstance)(tag, TagOpen) else tag,  #145 (line in Coconut source)
        html)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withUrls)  #138 (line in Coconut source)


def _without_slash(path: str) -> str:  #150 (line in Coconut source)
    return path[1:] if path.startswith("/") else path  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_slash)  #150 (line in Coconut source)


def toUrl(path: str) -> str:  #153 (line in Coconut source)
    """
    toUrl :: FilePath -> String
    -- the URL of a file of the site: toUrl("foo/a b.html") == "/foo/a%20b.html"
    """  #157 (line in Coconut source)
    return "/" + escapeURIString(  #158 (line in Coconut source)
        lambda c: c == "/" or isUnreserved(c), _without_slash(removeWinPathSeparator(path)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toUrl)  #153 (line in Coconut source)


def toSiteRoot(url: str) -> str:  #163 (line in Coconut source)
    """
    toSiteRoot :: String -> String
    -- the way from a page to the top of the site: toSiteRoot("foo/bar.html") == ".."
    """  #167 (line in Coconut source)
    return removeWinPathSeparator(joinPath([  #168 (line in Coconut source)
        ".." for part in splitPath(takeDirectory(url)) if part not in (".", "/", "./")  #169 (line in Coconut source)
        ])) or "."  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSiteRoot)  #163 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def isExternal(url: str) -> bool:  #173 (line in Coconut source)
    """
    isExternal :: String -> Bool
    -- whether it's to another site
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(url.startswith)(("http://", "https://", "//"))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExternal)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def stripTags(html: str) -> str:  #181 (line in Coconut source)
    """
    stripTags :: String -> String
    -- without the tags
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)(r"<[^>]*(?:>|\Z)", "", html)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripTags)  #181 (line in Coconut source)


_ESCAPES = str.maketrans(  #189 (line in Coconut source)
    {"<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;", "'": "&#39;"})  #190 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def escapeHtml(text: str) -> str:  #194 (line in Coconut source)
    """
    escapeHtml :: String -> String
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(text.translate)(_ESCAPES)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeHtml)  #194 (line in Coconut source)


__all__ = [  #201 (line in Coconut source)
    "withTags",  #202 (line in Coconut source)
    "withTagList",  #203 (line in Coconut source)
    "withTagListM",  #204 (line in Coconut source)
    "demoteHeaders",  #205 (line in Coconut source)
    "demoteHeadersBy",  #206 (line in Coconut source)
    "getUrls",  #207 (line in Coconut source)
    "withUrls",  #208 (line in Coconut source)
    "toUrl",  #209 (line in Coconut source)
    "toSiteRoot",  #210 (line in Coconut source)
    "isExternal",  #211 (line in Coconut source)
    "stripTags",  #212 (line in Coconut source)
    "escapeHtml"]  #213 (line in Coconut source)
