#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90c7b871

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/Comments.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.Comments: comments, and which part of a program each one
of Haddock's belongs to.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #9 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import SrcSpan  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import SrcSpanInfo  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import srcSpanEnd  #10 (line in Coconut source)


@deriving(Ord)  #13 (line in Coconut source)
class Comment(_coconut.NamedTuple("Comment", [("multiline", 'bool'), ("span", 'SrcSpan'), ("text", 'str')])):  #14 (line in Coconut source)
    """
    data Comment = Comment Bool SrcSpan String
    -- is it between {- and -}?
    """  #18 (line in Coconut source)


    __slots__ = ()  #14 (line in Coconut source)
    _coconut_is_data = True  #14 (line in Coconut source)
    __match_args__ = ('multiline', 'span', 'text')  #14 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #14 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #14 (line in Coconut source)
    def __eq__(self, other):  #14 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #14 (line in Coconut source)
    def __hash__(self):  #14 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #14 (line in Coconut source)
    if not TYPE_CHECKING:  #14 (line in Coconut source)
        multiline: bool  #14 (line in Coconut source)
        span: SrcSpan  #14 (line in Coconut source)
        text: str  #14 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #14 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #14 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #14 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #14 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #14 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (multiline, span, text,) = _coconut.data_field_getters(3)  #14 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #14 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('multiline', 'span', 'text'))  #14 (line in Coconut source)

@deriving(Ord)  #21 (line in Coconut source)
class UnknownPragma(_coconut.NamedTuple("UnknownPragma", [("span", 'SrcSpan'), ("text", 'str')])):  #22 (line in Coconut source)
    """
    data UnknownPragma = UnknownPragma SrcSpan String
    """  #25 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('span', 'text')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        span: SrcSpan  #22 (line in Coconut source)
        text: str  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (span, text,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('span', 'text'))  #22 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    _Noted = _coconut.TypeAliasType("_Noted", '(_coconut.typing.Tuple[SrcSpanInfo, _coconut.typing.Sequence[Comment]])')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _Noted = _coconut_type_alias('_Noted', '(_coconut.typing.Tuple[SrcSpanInfo, _coconut.typing.Sequence[Comment]])', _coconut.globals())  #28 (line in Coconut source)



class _Finding(_coconut.NamedTuple("_Finding", [("comments", '_coconut.typing.Sequence[Comment]'), ("past", '_coconut.typing.Sequence[SrcSpanInfo]'), ("noted", '_coconut.typing.Sequence[_Noted]')])):  #31 (line in Coconut source)
    """
    data CommentAccumulator
    -- the comments that are left, the nodes since the last one, latest first,
    --  and comments that came after their nodes
    """  #36 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('comments', 'past', 'noted')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        comments: _coconut.typing.Sequence[Comment]  #31 (line in Coconut source)
        past: _coconut.typing.Sequence[SrcSpanInfo]  #31 (line in Coconut source)
        noted: _coconut.typing.Sequence[_Noted]  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comments, past, noted,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comments', 'past', 'noted'))  #31 (line in Coconut source)

def associateHaddock(tree: T.Any, comments: _coconut.typing.Sequence[Comment]) -> T.Any:  #39 (line in Coconut source)
    """
    associateHaddock
        :: (Annotated ast, Traversable ast)
        => (ast SrcSpanInfo, [Comment]) -> ast (SrcSpanInfo, [Comment])
    -- puts each comment that starts with | into the first node after it, and
    --  each that starts with ^ into the last one before it, with the comments
    --  that go on from them
    """  #47 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_noted_0 = mapAccumL(_associate, _Finding(comments, [], []), tree)  #49 (line in Coconut source)


    return mapAccumL(_merge, _last(_coconut_where_found_0), _coconut_where_noted_0)[1]  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(associateHaddock)  #39 (line in Coconut source)


def _merge(noted: _coconut.typing.Sequence[_Noted], node: _Noted) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Noted], _Noted]):  #52 (line in Coconut source)
    return ((noted[1:], (node[0], [*node[1], *noted[0][1]]))  #53 (line in Coconut source)
        if noted and noted[0][0] == node[0]  #54 (line in Coconut source)
        else (noted, node))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #52 (line in Coconut source)


def _last(found: _Finding) -> _coconut.typing.Sequence[_Noted]:  #59 (line in Coconut source)
    return ([*found.noted,  #61 (line in Coconut source)
            (_previous(found.past), [  #62 (line in Coconut source)
                found.comments[0], *takewhile((lambda c: _mark(c) == ""), found.comments[1:])])]  #63 (line in Coconut source)
        if found.comments and _mark(found.comments[0]) == "^"  #66 (line in Coconut source)
        else found.noted)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #59 (line in Coconut source)


def _mark(comment: Comment) -> str:  #71 (line in Coconut source)
    """What kind of comment it is: | or ^, or nothing."""  #72 (line in Coconut source)
    _coconut_where_text_0 = comment.text.lstrip()  #74 (line in Coconut source)


    return _coconut_where_text_0[:1] if _coconut_where_text_0[:1] in ("|", "^") else ""  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mark)  #71 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _associate(found: _Finding, src: SrcSpanInfo) -> (_coconut.typing.Tuple[_Finding, _Noted]):  #77 (line in Coconut source)
    """
    associate1
    """  #80 (line in Coconut source)
    if not found.comments:  #81 (line in Coconut source)
        return (found, (src, []))  #82 (line in Coconut source)
    first, *rest = found.comments  #83 (line in Coconut source)
    past = [src, *found.past]  #84 (line in Coconut source)
    if _mark(first) == "":  #85 (line in Coconut source)
        return (_Finding(rest, past, found.noted), (src, []))  #86 (line in Coconut source)
    if first.span >= src.srcInfoSpan:  #87 (line in Coconut source)
        return (  #88 (line in Coconut source)
            found._replace(past=past if _mark(first) == "^" else []), (src, []))  #89 (line in Coconut source)
    more = [*takewhile(  #91 (line in Coconut source)
        (lambda c: _mark(c) == "" and c.span < src.srcInfoSpan), rest),]  #92 (line in Coconut source)
    left = rest[len(more):]  #94 (line in Coconut source)
    if _mark(first) == "|":  #95 (line in Coconut source)
        return (_Finding(left, [], found.noted), (src, [first, *more]))  #96 (line in Coconut source)
    return _coconut_tail_call_of(_associate)(  #97 (line in Coconut source)
        _Finding(left, [], (  #98 (line in Coconut source)
            [*found.noted, (_previous(found.past), [first, *more])] if found.past  #99 (line in Coconut source)
            else found.noted)),  #100 (line in Coconut source)
        src)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_associate)  #77 (line in Coconut source)


def _previous(past: _coconut.typing.Sequence[SrcSpanInfo]) -> SrcSpanInfo:  #106 (line in Coconut source)
    """
    matchPreviousSrc
    -- the largest of those that end where the last one does
    """  #110 (line in Coconut source)
    _coconut_where_end_0 = srcSpanEnd(past[0].srcInfoSpan)  #112 (line in Coconut source)


    return [x for x in past if srcSpanEnd(x.srcInfoSpan) == _coconut_where_end_0][-1]  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_previous)  #106 (line in Coconut source)


__all__ = [  #115 (line in Coconut source)
    "associateHaddock",  #116 (line in Coconut source)
    "Comment",  #117 (line in Coconut source)
    "UnknownPragma"]  #118 (line in Coconut source)
