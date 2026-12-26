#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2124eace

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Algebra/Graph/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Graph.Internal: what every type of graph has in common.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from numbers import Number as _Number  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.instances import noInstance  #8 (line in Coconut source)
from prelude.base.show import showParen  #9 (line in Coconut source)
from prelude.base.show import showsPrec  #9 (line in Coconut source)
from prelude.base.show import showString  #9 (line in Coconut source)


class Algebraic():  #12 (line in Coconut source)
    """
    The base class of graphs. A type of graph has __overlay__ and
    __connect__, and the static methods __vertex__ and __mempty__, whose
    value is the empty graph; from these it gets the arithmetic of Haskell's
    Num instance, where + is overlay, * is connect, and numbers and strs are
    vertices, so that 1 * (2 + vertex(3)) has edges from 1 to 2 and 3.
    """  #19 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)

    @_coconut_tco  #22 (line in Coconut source)
    def __overlay__(self, other: T.Any) -> T.Any:  #22 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("Graph", self)  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __connect__(self, other: T.Any) -> T.Any:  #24 (line in Coconut source)
        return _coconut_tail_call_of(noInstance)("Graph", self)  #24 (line in Coconut source)


    @staticmethod  #26 (line in Coconut source)
    def __vertex__(x: T.Any) -> T.Any:  #27 (line in Coconut source)
        raise NotImplementedError  #28 (line in Coconut source)


    @classmethod  #30 (line in Coconut source)
    @_coconut_tco  #31 (line in Coconut source)
    def __literal__(cls, x: T.Any) -> T.Any:  #31 (line in Coconut source)
        """What a number or a str is in arithmetic, which is a vertex unless a type says otherwise."""  #32 (line in Coconut source)
        return _coconut_tail_call_of(cls.__vertex__)(x)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __mappend__(self, other: T.Any) -> T.Any:  #35 (line in Coconut source)
        return _coconut_tail_call_of(self.__overlay__)(other)  #35 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #37 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #37 (line in Coconut source)
        return _coconut_tail_call_of(self.__overlay__)(_operand(self, other))  # type: ignore[override]  #37 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Self:  #39 (line in Coconut source)
        return _coconut_tail_call_of(_operand(self, other).__overlay__)(self)  #39 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #41 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #41 (line in Coconut source)
        return _coconut_tail_call_of(self.__connect__)(_operand(self, other))  # type: ignore[override]  #41 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #43 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Self:  # type: ignore[override]  #43 (line in Coconut source)
        return _coconut_tail_call_of(_operand(self, other).__connect__)(self)  # type: ignore[override]  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore[override]  #43 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _operand(graph: T.Any, x: T.Any) -> T.Any:  #46 (line in Coconut source)
        """What a graph is put together with, where a number or a str is a vertex."""  #46 (line in Coconut source)

        _coconut_case_item_0 = x  #49 (line in Coconut source)
        if _coconut.bool():  #49 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #49 (line in Coconut source)
            return _coconut_case_x_0  #49 (line in Coconut source)
        _coconut_case_item_1 = x  #50 (line in Coconut source)
        if _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #50 (line in Coconut source)
            return type(graph).__literal__(_coconut_case_x_1)  #50 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #51 (line in Coconut source)
        return noInstance("Graph", _coconut_case_x_2)  #51 (line in Coconut source)


else:  #46 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    @_coconut_match_params('0 graph, x', {"graph": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #46 (line in Coconut source)
    def _operand(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #46 (line in Coconut source)
        """What a graph is put together with, where a number or a str is a vertex."""  #46 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #46 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #46 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #46 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #46 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #49 (line in Coconut source)
                if (defines)(_coconut_match_temp_0, "__overlay__"):  #49 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                x = _coconut_match_set_name_x  #49 (line in Coconut source)

                return x  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("graph" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("graph")  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_set_name_graph = _coconut_match_temp_1  #50 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, (_Number, str)):  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                graph = _coconut_match_set_name_graph  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return _coconut_tail_call_of(type(graph).__literal__)(x)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Graph", x)  #51 (line in Coconut source)



        if _coconut_match_check_0 is False:  #46 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _operand', _coconut_match_args, _coconut_match_kwargs)  #46 (line in Coconut source)




_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", bound='type', infer_variance=True)  #54 (line in Coconut source)

def ordered(cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #54 (line in Coconut source)
    """Compares the values of a class by what their __orderKey__ gives."""  #55 (line in Coconut source)
    for_each = {"__lt__": (_coconut.operator.lt), "__le__": (_coconut.operator.le), "__gt__": (_coconut.operator.gt), "__ge__": (_coconut.operator.ge)}  #56 (line in Coconut source)
    consume(starmap(lambda name, op: setattr(cls, name, _comparing(op)), for_each.items()))  #57 (line in Coconut source)
    return cls  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ordered)  #54 (line in Coconut source)


def _comparing(op: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> (_coconut.typing.Callable[[T.Any, T.Any], bool]):  #61 (line in Coconut source)
    return lambda x, y: op(  #62 (line in Coconut source)
        x.__orderKey__(), y.__orderKey__()  #63 (line in Coconut source)
        ) if (defines)(y, "__orderKey__") else NotImplemented  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparing)  #61 (line in Coconut source)


def postorder(children: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], root: T.Any) -> _coconut.typing.Iterable[T.Any]:  #67 (line in Coconut source)
    """
    The nodes of an expression, each after what's in it, from left to right.
    However deep the expression is, this takes none of the stack.
    """  #71 (line in Coconut source)

    def visit(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  #73 (line in Coconut source)
        if not stack:  #74 (line in Coconut source)
            return None  #75 (line in Coconut source)
        node, rest = stack  #76 (line in Coconut source)
        return (node, reduce(lambda below, child: (child, below), children(node), rest))  #77 (line in Coconut source)

    # (each node comes before what's in it, and from right to left, so backwards it's the other way)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(visit, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #73 (line in Coconut source)


    return reversed(list(unfold(visit, (root, ()))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postorder)  #67 (line in Coconut source)


def foldNodes(  #83 (line in Coconut source)
    children: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]],  #84 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, _coconut.typing.Sequence[T.Any]], T.Any],  #85 (line in Coconut source)
    root: T.Any  #86 (line in Coconut source)
    ) -> T.Any:  #87 (line in Coconut source)
    """Folds an expression, whose nodes have either no children or two of them, from its leaves up."""  #88 (line in Coconut source)

    def build(values: T.Any, node: T.Any) -> T.Any:  #90 (line in Coconut source)
        if not children(node):  #91 (line in Coconut source)
            return (combine(node, ()), values)  #92 (line in Coconut source)
        right, (left, rest) = values  #93 (line in Coconut source)
        return (combine(node, (left, right)), rest)  #94 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(build, None, lambda: {"T": lambda: T})  #90 (line in Coconut source)


    return reduce(build, postorder(children, root), ())[0]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldNodes)  #83 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #99 (line in Coconut source)

def pairs(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])]:  #99 (line in Coconut source)
    """Each value with the next one, where the first is next after the last."""  #100 (line in Coconut source)
    items = list(xs)  #101 (line in Coconut source)
    return list(zip(items, items[1:] + items[:1]))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairs)  #99 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def showGraph(  #105 (line in Coconut source)
    d: int,  #106 (line in Coconut source)
    names: (_coconut.typing.Tuple[str, str, str, str]),  #107 (line in Coconut source)
    graph: (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any], T.Any])) -> (  #108 (line in Coconut source)
    _coconut.typing.Callable[[str], str]):  #109 (line in Coconut source)
    """
    Shows a graph with functions of these names (of a vertex, vertices, an
    edge, and edges) that would make it, from its vertices, its edges, and
    those of its vertices that are in edges.
    """  #114 (line in Coconut source)
    vertex, vertices, edge, edges = names  #115 (line in Coconut source)
    vs, es, used = graph  #116 (line in Coconut source)

    def shown(one: str, many: str, xs: T.List[T.Any]) -> (_coconut.typing.Callable[[str], str]):  #118 (line in Coconut source)
        if len(xs) != 1:  #119 (line in Coconut source)
            return lambda s: many + " " + showsPrec(11, xs)(s)  #120 (line in Coconut source)
        args = xs[0] if one == edge else (xs[0],)  #121 (line in Coconut source)
        return lambda s: one + "".join((" " + showsPrec(11, x)("") for x in args)) + s  #122 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"str": lambda: str, "T": lambda: T, "_coconut": lambda: _coconut})  #118 (line in Coconut source)


    if not vs:  #124 (line in Coconut source)
        return _coconut_tail_call_of(showString)("empty")  #125 (line in Coconut source)
    if not es:  #126 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, shown(vertex, vertices, vs))  #127 (line in Coconut source)
    alone = [v for v in vs if v not in used]  #128 (line in Coconut source)
    if not alone:  #129 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, shown(edge, edges, es))  #130 (line in Coconut source)
    return _coconut_tail_call_of(showParen)(d > 10, lambda s: (  #131 (line in Coconut source)
        "overlay ("  #132 (line in Coconut source)
        + shown(vertex, vertices, alone)("")  #133 (line in Coconut source)
        + ") ("  #134 (line in Coconut source)
        + shown(edge, edges, es)("")  #135 (line in Coconut source)
        + ")"  #136 (line in Coconut source)
        + s))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showGraph)  #105 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def methodOf(example: T.Any, name: str) -> T.Any:  #141 (line in Coconut source)
    """A class method of whatever type of graph this is, for Algebra.Graph.Class."""  #142 (line in Coconut source)
    if (defines)(example, name):  #143 (line in Coconut source)
        return _coconut_tail_call_of(method)(example, name)  #143 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("Graph", example)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(methodOf)  #141 (line in Coconut source)


__all__ = [  #146 (line in Coconut source)
    "Algebraic",  #147 (line in Coconut source)
    "ordered",  #148 (line in Coconut source)
    "postorder",  #149 (line in Coconut source)
    "foldNodes",  #150 (line in Coconut source)
    "pairs",  #151 (line in Coconut source)
    "showGraph",  #152 (line in Coconut source)
    "methodOf"]  #153 (line in Coconut source)
