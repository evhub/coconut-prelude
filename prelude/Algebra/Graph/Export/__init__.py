#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b014e8c

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Algebra/Graph/Export/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Export (from the algebraic-graphs package): writing graphs as
text, from what's written for each vertex and each edge. Export.Dot does so
for Graphviz.

    line = x => literal(f"{x}\\n")
    render(export(line, (x, y) => literal(f"{x} -> {y}\\n"), path([1, 2]))) == "1\\n2\\n1 -> 2\\n"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Algebra.Graph.ToGraph import edgeList  #12 (line in Coconut source)
from prelude.Algebra.Graph.ToGraph import toAdjacencyMap  #12 (line in Coconut source)
from prelude.Algebra.Graph.ToGraph import vertexList  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Doc(_coconut.data_own.lt, _coconut.NamedTuple("Doc", [("parts", '_coconut.typing.Sequence[str]')])):  #17 (line in Coconut source)
        pass  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_data_fields_Doc = _coconut.NamedTuple("Doc", [("parts", '_coconut.typing.Sequence[str]')])  #17 (line in Coconut source)
@derive_data_methods  #16 (line in Coconut source)
class Doc(_coconut_data_fields_Doc):  #17 (line in Coconut source)
    """
    newtype Doc s = Doc (List s)
    -- text in pieces, where none at all is less than an empty one
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('parts',)  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        parts: _coconut.typing.Sequence[str]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @_coconut_tco  #22 (line in Coconut source)
    def __show__(self) -> str:  #22 (line in Coconut source)
        return _coconut_tail_call_of(show)(render(self))  #22 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #24 (line in Coconut source)
        return ((isinstance)(other, Doc)  #25 (line in Coconut source)
            and isEmpty(self) == isEmpty(other)  #26 (line in Coconut source)
            and render(self) == render(other))  #27 (line in Coconut source)


    def __hash__(self) -> int:  #30 (line in Coconut source)
        return hash((isEmpty(self), render(self)))  #30 (line in Coconut source)


    def __lt__(self, other: tuple) -> bool:  #32 (line in Coconut source)
        return _key(self) < _key(other)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __mappend__(self, other: Doc) -> Doc:  #34 (line in Coconut source)
        return _coconut_tail_call_of(Doc)((*self.parts, *other.parts))  #34 (line in Coconut source)


    @staticmethod  #36 (line in Coconut source)
    @_coconut_tco  #37 (line in Coconut source)
    def __mempty__() -> Doc:  #37 (line in Coconut source)
        return _coconut_tail_call_of(Doc)(())  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts',))  #37 (line in Coconut source)

def _key(x: T.Any) -> (_coconut.typing.Tuple[bool, str]):  #40 (line in Coconut source)
    return (not isEmpty(x), render(x))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key)  #40 (line in Coconut source)


def isEmpty(x: Doc) -> bool:  #43 (line in Coconut source)
    """isEmpty :: Doc s -> Bool -- (literal("") isn't)"""  #44 (line in Coconut source)
    return not x.parts  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #43 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def literal(text: str) -> Doc:  #48 (line in Coconut source)
    """literal :: s -> Doc s"""  #49 (line in Coconut source)
    return _coconut_tail_call_of(Doc)((text,))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(literal)  #48 (line in Coconut source)


def render(x: Doc) -> str:  #53 (line in Coconut source)
    """render :: Monoid s => Doc s -> s"""  #54 (line in Coconut source)
    return "".join(x.parts)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(render)  #53 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _together(docs: _coconut.typing.Iterable[(_coconut.typing.Union[Doc, str])]) -> Doc:  #58 (line in Coconut source)
    return _coconut_tail_call_of(Doc)(tuple(flatten(((x,) if (_coconut.isinstance)(x, str) else x.parts for x in docs))))  #59 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(_together)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x: Doc, y: Doc) -> Doc:  #65 (line in Coconut source)
    """(<+>) :: IsString s => Doc s -> Doc s -> Doc s -- with a space between them, unless one of them is empty"""  #66 (line in Coconut source)
    if isEmpty(x):  #67 (line in Coconut source)
        return y  #67 (line in Coconut source)
    if isEmpty(y):  #67 (line in Coconut source)
        return x  #67 (line in Coconut source)
    return _coconut_tail_call_of(_together)([x, " ", y])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2b_U3e)  #65 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def brackets(x: Doc) -> Doc:  #70 (line in Coconut source)
    """brackets :: IsString s => Doc s -> Doc s"""  #71 (line in Coconut source)
    return _coconut_tail_call_of(_together)(["[", x, "]"])  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def doubleQuotes(x: Doc) -> Doc:  #75 (line in Coconut source)
    """doubleQuotes :: IsString s => Doc s -> Doc s"""  #76 (line in Coconut source)
    return _coconut_tail_call_of(_together)(['"', x, '"'])  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleQuotes)  #75 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def indent(spaces: int, x: Doc) -> Doc:  #80 (line in Coconut source)
    """indent :: IsString s => Int -> Doc s -> Doc s"""  #81 (line in Coconut source)
    return _coconut_tail_call_of(_together)([" " * spaces, x])  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #80 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def unlines(docs: _coconut.typing.Iterable[Doc]) -> Doc:  #85 (line in Coconut source)
    """unlines :: IsString s => [Doc s] -> Doc s"""  #86 (line in Coconut source)
    return _coconut_tail_call_of(_together)(flatten(((x, "\n") for x in docs)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #85 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def export(vertex: _coconut.typing.Callable[[T.Any], Doc], edge: _coconut.typing.Callable[[T.Any, T.Any], Doc], g: T.Any) -> Doc:  #90 (line in Coconut source)
    """
    export :: (Ord a, ToGraph g, ToVertex g ~ a) => (a -> Doc s) -> (a -> a -> Doc s) -> g -> Doc s
    -- all of the vertices, then all of the edges, in order
    """  #94 (line in Coconut source)
    sets = toAdjacencyMap(g)  #95 (line in Coconut source)
    return _coconut_tail_call_of(_together)(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: map(vertex, vertexList(sets)), lambda: starmap(edge, edgeList(sets))))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(export)  #90 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "Doc",  #100 (line in Coconut source)
    "isEmpty",  #101 (line in Coconut source)
    "literal",  #102 (line in Coconut source)
    "render",  #103 (line in Coconut source)
    "brackets",  #104 (line in Coconut source)
    "doubleQuotes",  #105 (line in Coconut source)
    "indent",  #106 (line in Coconut source)
    "unlines",  #107 (line in Coconut source)
    "export", "_coconut_op_U3c_U2b_U3e"]  #108 (line in Coconut source)
