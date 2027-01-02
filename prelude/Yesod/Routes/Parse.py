#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d50e00e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Routes/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Routes.Parse: a site's routes, from text with one on each line:

    /                HomeR    GET
    /blog/#id        BlogR    GET POST
    /wiki/*page      WikiR
    /static          StaticR  Static getStatic
    /admin           AdminR:
        /            DashboardR  GET
        /user/#name  UserR       GET !needs=root

Each has a path, the name of the route's constructor, and the methods that it
has handlers for, such as getHomeR and postBlogR (or, if it has none, it's
handleWikiR, for any method). A piece of a path that starts with a # is a field
of the constructor, and one that starts with a * (or a +) is a field with all of
the pieces that are left. What comes after that is the field's name; in Haskell
it's the field's type, which here the constructor says:

    data BlogR(id: int)

A route that leads to another site, a subsite, has the site's type, and the
function that gets it from this one. One whose line ends with a colon has routes
inside of it, which are indented. Words that start with a ! are attributes, which
routeAttrs finds. Two dashes start a comment, and a backslash at the end of a
line goes on with it on the next.

No two routes may match the same path, unless there's a ! at the start of one's
path, or of the piece that they both match (#!id).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import re as _re  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    import typing as T  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    try:  #32 (line in Coconut source)
        T = _coconut.typing  #32 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #32 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #32 (line in Coconut source)

from prelude.base.types import Just  #34 (line in Coconut source)
from prelude.base.types import Maybe  #34 (line in Coconut source)
from prelude.base.types import error  #34 (line in Coconut source)
from prelude.base.types import nothing  #34 (line in Coconut source)
from prelude.Text.Shakespeare.Base import read_template  #35 (line in Coconut source)
from prelude.Yesod.Routes.Overlap import findOverlapNames  #36 (line in Coconut source)
from prelude.Yesod.Routes.TH import Dispatch  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Dynamic  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Methods  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Piece  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Resource  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceLeaf  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceParent  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import ResourceTree  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Static  #37 (line in Coconut source)
from prelude.Yesod.Routes.TH import Subsite  #37 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    _Tree = _coconut.TypeAliasType("_Tree", 'ResourceTree[str]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _Tree = _coconut_type_alias('_Tree', 'ResourceTree[str]', _coconut.globals())  #51 (line in Coconut source)



@_coconut_tco  #54 (line in Coconut source)
def parseRoutes(s: str) -> _coconut.typing.Sequence[_Tree]:  #54 (line in Coconut source)
    """
    parseRoutes :: QuasiQuoter
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(_without_overlap)(parseRoutesNoCheck(s))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRoutes)  #54 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _without_overlap(trees: _coconut.typing.Sequence[_Tree]) -> _coconut.typing.Sequence[_Tree]:  #61 (line in Coconut source)
    _coconut_where_overlaps_0 = findOverlapNames(trees)  #66 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #67 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #67 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #67 (line in Coconut source)
            x = _coconut.unmatched  #67 (line in Coconut source)
            y = _coconut.unmatched  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #67 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_0[0]  #67 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_0[1]  #67 (line in Coconut source)
        if _coconut_match_kwargs:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)
        x = _coconut_match_set_name_x  #67 (line in Coconut source)
        y = _coconut_match_set_name_y  #67 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #67 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #67 (line in Coconut source)
        return f"{x} and {y}"  #67 (line in Coconut source)

    _coconut_where_show_pair_0 = _coconut_lambda_0  #67 (line in Coconut source)


    if _coconut_where_overlaps_0:  #62 (line in Coconut source)
        return _coconut_tail_call_of(error)("Overlapping routes:\n" + "\n".join(map(_coconut_where_show_pair_0, _coconut_where_overlaps_0)))  #62 (line in Coconut source)
    return trees  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_overlap)  #61 (line in Coconut source)


def parseRoutesNoCheck(s: str) -> _coconut.typing.Sequence[_Tree]:  #70 (line in Coconut source)
    """
    parseRoutesNoCheck :: QuasiQuoter
    -- the first of two routes that overlap is the one that's used
    """  #74 (line in Coconut source)
    _coconut_where_lines_0 = s.replace("\r", "").replace("\\\n", "").split("\n")  #76 (line in Coconut source)


    return _siblings(0, [line for line in _coconut_where_lines_0 if line.strip()], [])[0]  #75 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRoutesNoCheck)  #70 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def parseRoutesFile(path: str) -> _coconut.typing.Sequence[_Tree]:  #79 (line in Coconut source)
    """
    parseRoutesFile :: FilePath -> Q Exp
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(parseRoutes)(read_template(path))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRoutesFile)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def parseRoutesFileNoCheck(path: str) -> _coconut.typing.Sequence[_Tree]:  #86 (line in Coconut source)
    """
    parseRoutesFileNoCheck :: FilePath -> Q Exp
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(parseRoutesNoCheck)(read_template(path))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRoutesFileNoCheck)  #86 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _siblings(indent: int, lines: _coconut.typing.Sequence[str], before: _coconut.typing.Sequence[_Tree]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Tree], _coconut.typing.Sequence[str]]):  #93 (line in Coconut source)
    """The routes that are indented at least so much, and the lines after them."""  #94 (line in Coconut source)
    if not lines or _indent(lines[0]) < indent:  #95 (line in Coconut source)
        return (before, lines)  #96 (line in Coconut source)
    words = (  #97 (line in Coconut source)
        (list)(  #101 (line in Coconut source)
        (takewhile)(lambda word: not word.startswith("--"),  #100 (line in Coconut source)
        (_words)(  #99 (line in Coconut source)
        lines[0]))))  #98 (line in Coconut source)
    if not words:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_siblings)(indent, lines[1:], before)  #104 (line in Coconut source)
    found, rest = _route(_indent(lines[0]), lines[0], words, lines[1:])  #105 (line in Coconut source)
    return _coconut_tail_call_of(_siblings)(indent, rest, [*before, found])  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_siblings)  #93 (line in Coconut source)


def _indent(line: str) -> int:  #109 (line in Coconut source)
    return len(line) - len(line.lstrip(" "))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indent)  #109 (line in Coconut source)


_word = _re.compile(r"(?:\{[^{}]*\}|[^\s{])+")  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _words(line: str) -> _coconut.typing.Sequence[str]:  #115 (line in Coconut source)
    """A line's words, where what's in braces is never split."""  #116 (line in Coconut source)
    if _word.sub("", line).strip():  #119 (line in Coconut source)
        return _coconut_tail_call_of(error)("Invalid resource line (curly brackets that don't match): " + line)  #118 (line in Coconut source)
    return _coconut_tail_call_of(_word.findall)(line)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_words)  #115 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _route(indent: int, line: str, words: _coconut.typing.Sequence[str], rest: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[_Tree, _coconut.typing.Sequence[str]]):  #124 (line in Coconut source)
    colon = next((i for i, word in enumerate(words) if word.endswith(":")), None)  #125 (line in Coconut source)
    if colon is None and len(words) < 2:  #126 (line in Coconut source)
        return _coconut_tail_call_of(error)("Invalid resource line: " + line)  #127 (line in Coconut source)
    pieces, multi, check = _path(words[0])  #128 (line in Coconut source)
    if colon is None:  #129 (line in Coconut source)
        attrs = [word[1:] for word in words[2:] if word.startswith("!")]  #130 (line in Coconut source)
        dispatch = _dispatch([w for w in words[2:] if not w.startswith("!")], multi)  #131 (line in Coconut source)
        return (ResourceLeaf(Resource(words[1], pieces, dispatch, attrs, check)), rest)  #132 (line in Coconut source)
    parent_attrs = [word.rstrip(":")[1:] for word in words[2:]]  #133 (line in Coconut source)
    if colon != len(words) - 1 or not all((w.startswith("!") for w in words[2:])):  #134 (line in Coconut source)
        return _coconut_tail_call_of(error)("Invalid resource line: " + line)  #135 (line in Coconut source)
    if multi != nothing:  #136 (line in Coconut source)
        return _coconut_tail_call_of(error)("Parent routes cannot have a multipiece: " + words[0])  #137 (line in Coconut source)
    children, after = _siblings(indent + 1, rest, [])  #138 (line in Coconut source)
    return (  #139 (line in Coconut source)
        ResourceParent(  #140 (line in Coconut source)
            words[1].rstrip(":"),  #141 (line in Coconut source)
            check,  #142 (line in Coconut source)
            frozenset(parent_attrs),  #143 (line in Coconut source)
            pieces,  #144 (line in Coconut source)
            [_with_attrs(parent_attrs, child) for child in children]),  #145 (line in Coconut source)
        after)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_route)  #124 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _with_attrs(attrs: _coconut.typing.Sequence[str], tree: _Tree) -> _Tree:  #151 (line in Coconut source)
        """A route with its parent's attributes as well as its own."""  #151 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #151 (line in Coconut source)
            if _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceParent, 5)[0] or ResourceParent) or _coconut.isinstance(tree, _coconut.unhandled_data_type(ResourceLeaf, 1)[0] or ResourceLeaf):  #151 (line in Coconut source)
                pass  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(tree)  #151 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceParent):  #154 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[0]  #154 (line in Coconut source)
            check = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[1]  #154 (line in Coconut source)
            own = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[2]  #154 (line in Coconut source)
            pieces = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[3]  #154 (line in Coconut source)
            children = _coconut.data_fields_tuple(_coconut.fields_of(ResourceParent)(tree))[4]  #154 (line in Coconut source)
            return ResourceParent(  #154 (line in Coconut source)
                name, check, own, pieces, [_with_attrs(attrs, child) for child in children])  #155 (line in Coconut source)
        if _coconut.isinstance(tree, ResourceLeaf):  #157 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(ResourceLeaf)(tree))[0]  #157 (line in Coconut source)
            _coconut_where_given_0 = {attr.partition("=")[0] for attr in r.resourceAttrs if "=" in attr}  #160 (line in Coconut source)
            _coconut_where_inherited_0 = [  #161 (line in Coconut source)
                attr  #162 (line in Coconut source)
                for attr in attrs  #163 (line in Coconut source)
                if "=" not in attr or attr.partition("=")[0] not in _coconut_where_given_0]  #164 (line in Coconut source)


            return ResourceLeaf(  #157 (line in Coconut source)
                r._replace(resourceAttrs=[*_coconut_where_inherited_0, *r.resourceAttrs]))  #158 (line in Coconut source)

        raise _coconut.NotImplementedError  #151 (line in Coconut source)
else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('2 attrs, tree', {"attrs": '_coconut.typing.Sequence[str]', "tree": '_Tree', "return": '_Tree'})  #151 (line in Coconut source)
    def _with_attrs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
        """A route with its parent's attributes as well as its own."""  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attrs" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                _coconut_match_set_name_attrs = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ResourceParent if TYPE_CHECKING or _coconut_type(ResourceParent) is _coconut_type else _coconut_checkable(ResourceParent)):  #154 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ResourceParent, 'ResourceParent', 5)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_2[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_check = _coconut_match_temp_2[1]  #154 (line in Coconut source)
                        _coconut_match_set_name_own = _coconut_match_temp_2[2]  #154 (line in Coconut source)
                        _coconut_match_set_name_pieces = _coconut_match_temp_2[3]  #154 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_2[4]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, ResourceParent, 'ResourceParent', 5, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #154 (line in Coconut source)
                name = _coconut_match_set_name_name  #154 (line in Coconut source)
                check = _coconut_match_set_name_check  #154 (line in Coconut source)
                own = _coconut_match_set_name_own  #154 (line in Coconut source)
                pieces = _coconut_match_set_name_pieces  #154 (line in Coconut source)
                children = _coconut_match_set_name_children  #154 (line in Coconut source)

                return _coconut_tail_call_of(ResourceParent)(  #154 (line in Coconut source)
                    name, check, own, pieces, [_with_attrs(attrs, child) for child in children])  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("attrs" not in _coconut_match_kwargs):  #157 (line in Coconut source)
                _coconut_match_set_name_attrs = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, ResourceLeaf if TYPE_CHECKING or _coconut_type(ResourceLeaf) is _coconut_type else _coconut_checkable(ResourceLeaf)):  #157 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ResourceLeaf, 'ResourceLeaf', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_4[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #157 (line in Coconut source)
                        _coconut_match_check_0 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, ResourceLeaf, 'ResourceLeaf', 1, ())  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                attrs = _coconut_match_set_name_attrs  #157 (line in Coconut source)
                r = _coconut_match_set_name_r  #157 (line in Coconut source)

                _coconut_where_given_0 = {attr.partition("=")[0] for attr in r.resourceAttrs if "=" in attr}  #160 (line in Coconut source)
                _coconut_where_inherited_0 = [attr  #162 (line in Coconut source)
                    for attr in attrs  #163 (line in Coconut source)
                    if "=" not in attr or attr.partition("=")[0] not in _coconut_where_given_0]  #164 (line in Coconut source)


                return _coconut_tail_call_of(ResourceLeaf)(  #157 (line in Coconut source)
                    r._replace(resourceAttrs=[*_coconut_where_inherited_0, *r.resourceAttrs]))  #158 (line in Coconut source)


        if not _coconut_match_check_0:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_attrs', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #151 (line in Coconut source)




if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def _dispatch(words: _coconut.typing.Sequence[str], multi: Maybe[str]) -> Dispatch[str]:  #168 (line in Coconut source)

        if all((word.isupper() for word in words)):  #170 (line in Coconut source)
            return Methods(multi, words)  #170 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #171 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and not _coconut.isinstance(words, (_coconut.str, _coconut.bytes)) and _coconut.len(words) == 2:  #172 (line in Coconut source)
            site = getter = _coconut_sentinel  #171 (line in Coconut source)
            return (Subsite(site, getter)  #172 (line in Coconut source)
                if multi == nothing  #173 (line in Coconut source)
                else error("Subsites cannot have a multipiece"))  #174 (line in Coconut source)
        return error("Invalid list of methods: " + " ".join(words))  #176 (line in Coconut source)


# Paths:


else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('0 words, multi', {"words": '_coconut.typing.Sequence[str]', "multi": 'Maybe[str]', "return": 'Dispatch[str]'})  #168 (line in Coconut source)
    def _dispatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #168 (line in Coconut source)
        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("words" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("multi" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("words")  #170 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("multi")  #170 (line in Coconut source)
                _coconut_match_set_name_words = _coconut_match_temp_5  #170 (line in Coconut source)
                _coconut_match_set_name_multi = _coconut_match_temp_6  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                words = _coconut_match_set_name_words  #170 (line in Coconut source)
                multi = _coconut_match_set_name_multi  #170 (line in Coconut source)
                if all((word.isupper() for word in words)):  #170 (line in Coconut source)

                    return _coconut_tail_call_of(Methods)(multi, words)  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_1 = False  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("multi" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #171 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("multi")  #171 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #171 (line in Coconut source)
                    _coconut_match_set_name_site = _coconut_match_temp_7[0]  #171 (line in Coconut source)
                    _coconut_match_set_name_getter = _coconut_match_temp_7[1]  #171 (line in Coconut source)
                    _coconut_match_set_name_multi = _coconut_match_temp_8  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                site = _coconut_match_set_name_site  #171 (line in Coconut source)
                getter = _coconut_match_set_name_getter  #171 (line in Coconut source)
                multi = _coconut_match_set_name_multi  #171 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #171 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([site, getter], multi)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)

                if multi == nothing:  #173 (line in Coconut source)
                    return _coconut_tail_call_of(Subsite)(site, getter)  #172 (line in Coconut source)
                return _coconut_tail_call_of(error)("Subsites cannot have a multipiece")  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("words" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                _coconut_match_set_name_words = _coconut_match_args[0]  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                words = _coconut_match_set_name_words  #176 (line in Coconut source)

                return _coconut_tail_call_of(error)("Invalid list of methods: " + " ".join(words))  #176 (line in Coconut source)






        if _coconut_match_check_1 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dispatch', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def _path(s: str) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Piece[str]], Maybe[str], bool]):  #182 (line in Coconut source)
    """A path's pieces, the name of its multipiece, and whether it may not overlap."""  #183 (line in Coconut source)
    path = _after("/", _after("!", s))  #184 (line in Coconut source)
    parsed = [_piece(piece) for piece in path.split("/") if piece]  #185 (line in Coconut source)
    check = not s.startswith("!") and all((found[2] for found in parsed))  #186 (line in Coconut source)
    multis = [i for i, found in enumerate(parsed) if found[0]]  #187 (line in Coconut source)
    if multis and multis != [len(parsed) - 1,]:  #188 (line in Coconut source)
        return _coconut_tail_call_of(error)("Multipiece must be last piece: " + s)  #189 (line in Coconut source)
    pieces = [piece for is_multi, piece, _ in parsed if not is_multi]  #190 (line in Coconut source)
    multi = Just(T.cast(T.Any, parsed[-1][1]).typ) if multis else nothing  #191 (line in Coconut source)
    return (pieces, multi, check)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #182 (line in Coconut source)


def _after(prefix: str, s: str) -> str:  #195 (line in Coconut source)
    return (s[len(prefix):] if s.startswith(prefix) else s)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #195 (line in Coconut source)


def _piece(s: str) -> (_coconut.typing.Tuple[bool, Piece[str], bool]):  #200 (line in Coconut source)
    """Whether a piece is a multipiece, what it is, and whether it may not overlap."""  #201 (line in Coconut source)
    kind = s.lstrip("!")[:1]  #202 (line in Coconut source)
    marked = s.startswith("!") or kind in ("#", "*", "+") and s[1:2] == "!"  #203 (line in Coconut source)
    plain = _after("!", s)  #204 (line in Coconut source)
    if kind in ("#", "*", "+"):  #205 (line in Coconut source)
        name = _after("!", plain[1:])  #206 (line in Coconut source)
        return (kind != "#", Dynamic(_without_braces(name)), not marked)  #207 (line in Coconut source)
    return (False, Static(plain), not marked)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piece)  #200 (line in Coconut source)


def _without_braces(name: str) -> str:  #211 (line in Coconut source)
    return (name[1:-1] if name.startswith("{") and name.endswith("}") else name)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_braces)  #211 (line in Coconut source)


__all__ = [  #216 (line in Coconut source)
    "parseRoutes",  #217 (line in Coconut source)
    "parseRoutesFile",  #218 (line in Coconut source)
    "parseRoutesNoCheck",  #219 (line in Coconut source)
    "parseRoutesFileNoCheck"]  #220 (line in Coconut source)
