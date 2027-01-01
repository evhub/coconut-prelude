#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59c4efbc

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Happy/GLR.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Happy.GLR: parsers for grammars where something can be read in more than
one way, as with happy --glr. They follow every way at once, and their result
is a forest, in which each part of the input has all of its branches:

    sums = glr({"int": int}, {"E": [
        ("E '+' E", (+)), ("E '*' E", (*)), ("int", ident),
    ]})
    match sums([1, "+", 2, "*", 3]):
        case ParseOK(root, forest):
            forest.values(root)         # [7, 9]
        case ParseError(rest, _): ...   # with what couldn't be there
        case ParseEOF(_): ...           # there should have been more

What they're made from is the same as for Text.Happy's happy, and precedence
still decides where it can. sums.ambiguous is for tokens that could be a few
things too: its argument has a list of them for each place.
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



from math import prod  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.Data.Graph import AcyclicSCC  #23 (line in Coconut source)
from prelude.Data.Graph import CyclicSCC  #23 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #23 (line in Coconut source)
from prelude.Text.Happy import Rules  #24 (line in Coconut source)
from prelude.Text.Happy import _Spec  #24 (line in Coconut source)
from prelude.Text.Happy import _specs  #24 (line in Coconut source)
from prelude.Text.Happy.Grammar import EOF  #25 (line in Coconut source)
from prelude.Text.Happy.Grammar import Precedence  #25 (line in Coconut source)
from prelude.Text.Happy.Grammar import toGrammar  #25 (line in Coconut source)
from prelude.Text.Happy.Tables import Accept  #26 (line in Coconut source)
from prelude.Text.Happy.Tables import Reduce  #26 (line in Coconut source)
from prelude.Text.Happy.Tables import Shift  #26 (line in Coconut source)
from prelude.Text.Happy.Tables import Tables  #26 (line in Coconut source)
from prelude.Text.Happy.Tables import genTables  #26 (line in Coconut source)
from prelude.Text.Happy.Tables import info  #26 (line in Coconut source)


class Node(_coconut.NamedTuple("Node", [("begin", 'int'), ("end", 'int'), ("symbol", 'str'), ("which", 'int')])):  #29 (line in Coconut source)
    """
    type ForestId = (Int, Int, GSymbol)
    -- a symbol that some of the tokens are, and, if it's a token that could
    --  be a few things, which one of them
    """  #34 (line in Coconut source)


    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('begin', 'end', 'symbol', 'which')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        begin: int  #29 (line in Coconut source)
        end: int  #29 (line in Coconut source)
        symbol: str  #29 (line in Coconut source)
        which: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (begin, end, symbol, which,) = _coconut.data_field_getters(4)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, begin: int, end: int, symbol: str, which: int=0):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (begin, end, symbol, which))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #29 (line in Coconut source)
        _field_defaults = {"which": __new__.__defaults__[0]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('begin', 'end', 'symbol', 'which'))  #29 (line in Coconut source)

class Branch(_coconut.NamedTuple("Branch", [("rule", 'int'), ("children", '_coconut.typing.Sequence[Node]')])):  #37 (line in Coconut source)
    """
    data Branch = Branch {b_sem :: GSem, b_nodes :: [ForestId]}
    -- one way to read a part: with which production, and its parts
    """  #41 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('rule', 'children')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        rule: int  #37 (line in Coconut source)
        children: _coconut.typing.Sequence[Node]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule, children,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule', 'children'))  #37 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #76 (line in Coconut source)
class Forest(_coconut.NamedTuple("Forest", [("branches", 'T.Mapping[Node, _coconut.typing.Sequence[Branch]]'), ("tokens", 'T.Mapping[Node, T.Any]'), ("actions", '_coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut.typing.Sequence[int], _coconut.typing.Callable[..., T.Any]]))]')])):  #44 (line in Coconut source)
    """
    type Forest = Map ForestId [Branch]
    -- with the values of its tokens, and what the rules do with their parts
    """  #52 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('branches', 'tokens', 'actions')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        branches: T.Mapping[Node, _coconut.typing.Sequence[Branch]]  #44 (line in Coconut source)
        tokens: T.Mapping[Node, T.Any]  #44 (line in Coconut source)
        actions: _coconut.typing.Sequence[((_coconut.typing.Tuple[_coconut.typing.Sequence[int], _coconut.typing.Callable[..., T.Any]]))]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (branches, tokens, actions,) = _coconut.data_field_getters(3)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

    @_coconut_tco  #54 (line in Coconut source)
    def values(self, root: Node) -> T.List[T.Any]:  #54 (line in Coconut source)
        """
        decode :: TreeDecode a => (ForestId -> [Branch]) -> Branch -> [a]
        -- what this is, for each of the ways to read it. Those that have the
        --  same thing inside of it, without any more tokens, are left out,
        --  since there's no end of them
        """  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.fold)(  #61 (line in Coconut source)
            (lambda x: [x,]),  #62 (line in Coconut source)
            (lambda ways: [  #63 (line in Coconut source)
                action(*(xs[i] for i in given))  #64 (line in Coconut source)
                for rule, parts in ways  #65 (line in Coconut source)
                for given, action in [self.actions[rule],]  #66 (line in Coconut source)
                for xs in cartesian_product(*parts)]),  #67 (line in Coconut source)
            root)  #69 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def ways(self, root: Node) -> int:  #72 (line in Coconut source)
        """In how many ways it can be read, which there can be too many of to go through."""  #73 (line in Coconut source)
        return _coconut_tail_call_of(self.fold)(const(1), (lambda ways: sum((prod(parts) for _, parts in ways))), root)  #74 (line in Coconut source)


    def fold(self, leaf: _coconut.typing.Callable[[T.Any], _coconut_typevar_A_0], node: _coconut.typing.Callable[[_coconut.typing.Sequence[((_coconut.typing.Tuple[int, _coconut.typing.Sequence[_coconut_typevar_A_0]]))]], _coconut_typevar_A_0], root: Node) -> _coconut_typevar_A_0:  #76 (line in Coconut source)
        """
        -- from the value of a token, and from the rules that something could
        --  be from with what came of their parts
        """  #80 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_lambda_0 = (lambda done, group: ({**done, **_folded(self, leaf, node, done, group)}))  #82 (line in Coconut source)
        else:  #82 (line in Coconut source)
            def _coconut_lambda_0(done, group):  #82 (line in Coconut source)
                return {**done, **_folded(self, leaf, node, done, group)}  #82 (line in Coconut source)

        return reduce(  #81 (line in Coconut source)
            (((lambda done, group: ({**done, **_folded(self, leaf, node, done, group)})) if TYPE_CHECKING else _coconut_lambda_0)),  #82 (line in Coconut source)
            stronglyConnComp(  #83 (line in Coconut source)
                [(n, n, parts) for n, parts in _inside(self, {}, [root,]).items()]),  #84 (line in Coconut source)
            _nothing_yet  #86 (line in Coconut source)
            )[root]  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('branches', 'tokens', 'actions'))  #81 (line in Coconut source)

_nothing_yet: dict[Node, T.Any] = {}  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _inside(  #93 (line in Coconut source)
    f: Forest,  #94 (line in Coconut source)
    seen: dict[Node, T.List[Node]],  #95 (line in Coconut source)
    new: _coconut.typing.Sequence[Node]  #96 (line in Coconut source)
    ) -> dict[Node, T.List[Node]]:  #97 (line in Coconut source)
    """All that's in some nodes, with what each has in it."""  #98 (line in Coconut source)
    while True:  #93 (line in Coconut source)
        _coconut_where_here_0 = {  #104 (line in Coconut source)
            n: [c for b in f.branches.get(n, ()) for c in b.children]  #105 (line in Coconut source)
            for n in new  #106 (line in Coconut source)
            if n not in seen}  #107 (line in Coconut source)


        if not _coconut_where_here_0:  #102 (line in Coconut source)
            return seen  #102 (line in Coconut source)
        try:  #102 (line in Coconut source)
            _coconut_tre_check_0 = _inside is _coconut_recursive_func_0  #102 (line in Coconut source)
        except _coconut.NameError:  #102 (line in Coconut source)
            _coconut_tre_check_0 = False  #102 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #102 (line in Coconut source)
            (f, seen, new,) = (f, {**seen, **_coconut_where_here_0}, [c for cs in _coconut_where_here_0.values() for c in cs],)  #102 (line in Coconut source)
            continue  #102 (line in Coconut source)
        else:  #102 (line in Coconut source)
            return _coconut_tail_call_of(_inside)(f, {**seen, **_coconut_where_here_0}, [c for cs in _coconut_where_here_0.values() for c in cs])  #102 (line in Coconut source)
        return None  #93 (line in Coconut source)

_coconut_recursive_func_0 = _inside  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #93 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    def _folded(f: Forest, leaf: T.Any, node: T.Any, done: T.Mapping[Node, T.Any], group: T.Any) -> T.Mapping[Node, T.Any]:  #111 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #111 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(AcyclicSCC, 1)[0] or AcyclicSCC) or _coconut.isinstance(group, _coconut.unhandled_data_type(CyclicSCC, 1)[0] or CyclicSCC):  #111 (line in Coconut source)
                pass  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(group)  #111 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AcyclicSCC, 'AcyclicSCC', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CyclicSCC, 'CyclicSCC', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        if _coconut.isinstance(group, AcyclicSCC):  #119 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(AcyclicSCC)(group))[0]  #119 (line in Coconut source)
            return {_coconut_case_n_0: _amount(f, leaf, node, done, _coconut.frozenset(), _coconut_case_n_0)}  #119 (line in Coconut source)
        if _coconut.isinstance(group, CyclicSCC):  #120 (line in Coconut source)
            ns = _coconut.data_fields_tuple(_coconut.fields_of(CyclicSCC)(group))[0]  #120 (line in Coconut source)
            return {n: _amount(f, leaf, node, done, _coconut.frozenset(), n) for n in ns}  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_match_params('5 f, leaf, node, done, group', {"f": 'Forest', "leaf": 'T.Any', "node": 'T.Any', "done": 'T.Mapping[Node, T.Any]', "group": 'T.Any', "return": 'T.Mapping[Node, T.Any]'})  #111 (line in Coconut source)
    def _folded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("f" not in _coconut_match_kwargs) and ("leaf" not in _coconut_match_kwargs) and ("node" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #119 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[1]  #119 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_args[2]  #119 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[3]  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[4]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AcyclicSCC if TYPE_CHECKING or _coconut_type(AcyclicSCC) is _coconut_type else _coconut_checkable(AcyclicSCC)):  #119 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_1[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #119 (line in Coconut source)
                        _coconut_match_check_0 = None  #119 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AcyclicSCC, 'AcyclicSCC', 1, ())  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                f = _coconut_match_set_name_f  #119 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #119 (line in Coconut source)
                node = _coconut_match_set_name_node  #119 (line in Coconut source)
                done = _coconut_match_set_name_done  #119 (line in Coconut source)
                n = _coconut_match_set_name_n  #119 (line in Coconut source)

                return {n: _amount(f, leaf, node, done, _coconut.frozenset(), n)}  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("f" not in _coconut_match_kwargs) and ("leaf" not in _coconut_match_kwargs) and ("node" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_set_name_leaf = _coconut_match_args[1]  #120 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_args[2]  #120 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[3]  #120 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CyclicSCC if TYPE_CHECKING or _coconut_type(CyclicSCC) is _coconut_type else _coconut_checkable(CyclicSCC)):  #120 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_ns = _coconut_match_temp_3[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #120 (line in Coconut source)
                        _coconut_match_check_0 = None  #120 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, CyclicSCC, 'CyclicSCC', 1, ())  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                f = _coconut_match_set_name_f  #120 (line in Coconut source)
                leaf = _coconut_match_set_name_leaf  #120 (line in Coconut source)
                node = _coconut_match_set_name_node  #120 (line in Coconut source)
                done = _coconut_match_set_name_done  #120 (line in Coconut source)
                ns = _coconut_match_set_name_ns  #120 (line in Coconut source)

                return {n: _amount(f, leaf, node, done, _coconut.frozenset(), n) for n in ns}  #121 (line in Coconut source)



        if not _coconut_match_check_0:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _folded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #111 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def _amount(  #124 (line in Coconut source)
    f: Forest,  #125 (line in Coconut source)
    leaf: T.Any,  #126 (line in Coconut source)
    node: T.Any,  #127 (line in Coconut source)
    done: T.Mapping[Node, T.Any],  #128 (line in Coconut source)
    around: frozenset[Node],  #129 (line in Coconut source)
    n: Node  #130 (line in Coconut source)
    ) -> T.Any:  #131 (line in Coconut source)
    _coconut_where_inside_0 = around | {n}  #140 (line in Coconut source)


    if n in done:  #132 (line in Coconut source)
        return done[n]  #132 (line in Coconut source)
    if n in f.tokens:  #133 (line in Coconut source)
        return _coconut_tail_call_of(leaf)(f.tokens[n])  #133 (line in Coconut source)
    return _coconut_tail_call_of(node)([  #134 (line in Coconut source)
            (b.rule, [_amount(f, leaf, node, done, _coconut_where_inside_0, c) for c in b.children])  #135 (line in Coconut source)
            for b in f.branches[n]  #136 (line in Coconut source)
            if _coconut_where_inside_0.isdisjoint(b.children)])  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_amount)  #124 (line in Coconut source)


class _coconut_union_GLRResult(_coconut.union_base):  #143 (line in Coconut source)
    """
    data GLRResult = ParseOK RootNode Forest | ParseError Tokens Forest | ParseEOF Forest
    -- what was read, or the tokens from the one that couldn't be there, or
    --  that there should have been more, with what had been read until then
    """  #148 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    if TYPE_CHECKING:  #143 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ParseOK], _coconut.typing.Type[ParseError], _coconut.typing.Type[ParseEOF]], ...]]'  #143 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_GLRResult]]'  #143 (line in Coconut source)
    else:  #143 (line in Coconut source)
        _coconut_union_variants = ('ParseOK', 'ParseError', 'ParseEOF')  #143 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_GLRResult = _coconut.class_named(_coconut_py_str('GLRResult'))(_coconut_union_GLRResult)  #143 (line in Coconut source)
class ParseOK(_coconut_union_GLRResult, _coconut.NamedTuple("ParseOK", [("root", 'Node'), ("forest", 'Forest')]), _coconut.union_variant):  #149 (line in Coconut source)
    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('root', 'forest')  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        root: Node  #149 (line in Coconut source)
        forest: Forest  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (root, forest,) = _coconut.data_field_getters(2)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('root', 'forest'))  #149 (line in Coconut source)
class ParseError(_coconut_union_GLRResult, _coconut.NamedTuple("ParseError", [("rest", '_coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]'), ("forest", 'Forest')]), _coconut.union_variant):  #150 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('rest', 'forest')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        rest: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]  #150 (line in Coconut source)
        forest: Forest  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rest, forest,) = _coconut.data_field_getters(2)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rest', 'forest'))  #150 (line in Coconut source)
class ParseEOF(_coconut_union_GLRResult, _coconut.NamedTuple("ParseEOF", [("forest", 'Forest')]), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ('forest',)  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        forest: Forest  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (forest,) = _coconut.data_field_getters(1)  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('forest',))  #151 (line in Coconut source)


# Stacks that share what they can:


if TYPE_CHECKING:  #143 (line in Coconut source)
    GLRResult: _coconut.typing.TypeAlias = ParseOK | ParseError | ParseEOF  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    _coconut_union_GLRResult.__union_variants__ = (ParseOK, ParseError, ParseEOF)  #143 (line in Coconut source)
    _coconut_union_GLRResult.__union__ = _coconut_union_GLRResult  #143 (line in Coconut source)
    GLRResult = _coconut_union_GLRResult  #143 (line in Coconut source)

if TYPE_CHECKING:  #157 (line in Coconut source)
    _At = _coconut.TypeAliasType("_At", '(_coconut.typing.Tuple[int, str, int])')  # type: _coconut.typing.TypeAlias  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    _At = _coconut_type_alias('_At', '(_coconut.typing.Tuple[int, str, int])', _coconut.globals())  #157 (line in Coconut source)



class _Level(_coconut.NamedTuple("_Level", [("place", 'int'), ("kind", 'str'), ("table", 'T.Mapping[int, T.Mapping[(_coconut.typing.Tuple[Node, _At]), T.Any]]')])):  #160 (line in Coconut source)
    """
    type FStack = TStack ForestId
    -- the states that there are at a place in the input, if the next token
    --  is of a kind. What's below each of them is some nodes, and the levels
    --  and states before those, where None is this level itself
    """  #166 (line in Coconut source)


    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('place', 'kind', 'table')  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        place: int  #160 (line in Coconut source)
        kind: str  #160 (line in Coconut source)
        table: T.Mapping[int, T.Mapping[(_coconut.typing.Tuple[Node, _At]), T.Any]]  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (place, kind, table,) = _coconut.data_field_getters(3)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('place', 'kind', 'table'))  #160 (line in Coconut source)

def _paths(level: _Level, state: int, n: int) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Sequence[Node], _Level, int])]:  #169 (line in Coconut source)
    """
    pop :: Int -> TStack a -> [([a], TStack a)]
    -- each way down through this many nodes
    """  #173 (line in Coconut source)
    return [((), level, state),] if n == 0 else [  #174 (line in Coconut source)
        ((*children, node), below, s)  #175 (line in Coconut source)
        for (node, (_, _, at)), lower in level.table[state].items()  #176 (line in Coconut source)
        for children, below, s in _paths((level if lower is None else lower), at, n - 1)]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paths)  #169 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _reduced(t: Tables, level: _Level) -> (_coconut.typing.Tuple[_Level, T.List[(_coconut.typing.Tuple[Node, Branch])]]):  #181 (line in Coconut source)
    """
    reduceAll :: [GSymbol] -> (Int, GSymbol) -> [FStack] -> PM [(FStack, Int)]
    -- everything that could end before the next token, in as many rounds as
    --  there's anything new in
    """  #186 (line in Coconut source)
    while True:  #181 (line in Coconut source)
        _coconut_where_found_0 = [(  #190 (line in Coconut source)
                t.states[at].gotos[p.name],  #192 (line in Coconut source)
                Node(  #193 (line in Coconut source)
                    children[0].begin if children else level.place, level.place, p.name),  #194 (line in Coconut source)
                (below.place, below.kind, at),  #196 (line in Coconut source)
                None if below is level else below,  #197 (line in Coconut source)
                Branch(a.rule, children))  #198 (line in Coconut source)
            for state in level.table  #200 (line in Coconut source)
            for a in _options(t, state, level.kind)  #201 (line in Coconut source)
            if (isinstance)(a, Reduce)  #202 (line in Coconut source)
            for p in [t.grammar.productions[a.rule],]  #203 (line in Coconut source)
            for children, below, at in _paths(level, state, len(p.symbols))]  #204 (line in Coconut source)
        _coconut_where_more_0 = level._replace(table=_joined(  #206 (line in Coconut source)
            level.table, [(to, (node, at), below) for to, node, at, below, _ in _coconut_where_found_0]))  #207 (line in Coconut source)


        if _edges(_coconut_where_more_0) == _edges(level):  #187 (line in Coconut source)
            return (level, [(node, branch) for _, node, _, _, branch in _coconut_where_found_0])  #187 (line in Coconut source)
        try:  #188 (line in Coconut source)
            _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #188 (line in Coconut source)
        except _coconut.NameError:  #188 (line in Coconut source)
            _coconut_tre_check_0 = False  #188 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #188 (line in Coconut source)
            (t, level,) = (t, _coconut_where_more_0,)  #188 (line in Coconut source)
            continue  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            return _coconut_tail_call_of(_reduced)(t, _coconut_where_more_0)  #188 (line in Coconut source)
        return None  #181 (line in Coconut source)

_coconut_recursive_func_1 = _reduced  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduced)  #181 (line in Coconut source)


def _edges(level: _Level) -> int:  #211 (line in Coconut source)
    return sum(_coconut.map(len, level.table.values()))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edges)  #211 (line in Coconut source)


def _joined(  #214 (line in Coconut source)
    table: T.Mapping[int, T.Mapping[T.Any, T.Any]],  #215 (line in Coconut source)
    new: _coconut.typing.Sequence[((_coconut.typing.Tuple[int, T.Any, T.Any]))]  #216 (line in Coconut source)
    ) -> T.Mapping[int, T.Mapping[T.Any, T.Any]]:  #217 (line in Coconut source)
    if TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((edge, below)) for [_coconut_wildcard, edge, below] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #222 (line in Coconut source)
    else:  #214 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #214 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_set_name_edge = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_match_set_name_below = _coconut.unmatched  #214 (line in Coconut source)
                edge = _coconut.unmatched  #222 (line in Coconut source)
                below = _coconut.unmatched  #222 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, edge, below))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #214 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, edge, below))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            _coconut_match_set_name_edge = _coconut_match_temp_4[1]  #214 (line in Coconut source)
            _coconut_match_set_name_below = _coconut_match_temp_4[2]  #214 (line in Coconut source)
            if _coconut_match_kwargs:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, edge, below))', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)
            edge = _coconut_match_set_name_edge  #214 (line in Coconut source)
            below = _coconut_match_set_name_below  #214 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #214 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, edge, below))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #214 (line in Coconut source)
            return (edge, below)  #222 (line in Coconut source)

    return {**table, **{  #218 (line in Coconut source)
            state: {**table.get(state, {}), **dict(edges)}  #220 (line in Coconut source)
            for state, edges in collectby(  #221 (line in Coconut source)
                _coconut.operator.itemgetter((0)), new, value_func=(((lambda _coconut_lambda_arg_0: ([((edge, below)) for [_coconut_wildcard, edge, below] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #222 (line in Coconut source)
            ).items()}}  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #214 (line in Coconut source)


def _options(t: Tables, state: int, kind: str) -> _coconut.typing.Sequence[T.Any]:  #228 (line in Coconut source)
    _coconut_where_cell_0 = t.actions[state].get(kind)  #230 (line in Coconut source)


    # Parsers:


    return [_coconut_where_cell_0.best, *_coconut_where_cell_0.others] if _coconut_where_cell_0 is not None else []  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #228 (line in Coconut source)


class GLRParser(_coconut.NamedTuple("GLRParser", [("tables", 'Tables'), ("specs", '_coconut.typing.Sequence[_Spec]')])):  #236 (line in Coconut source)
    """
    doParse :: [[UserDefTok]] -> GLRResult
    """  #239 (line in Coconut source)

    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('tables', 'specs')  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        tables: Tables  #236 (line in Coconut source)
        specs: _coconut.typing.Sequence[_Spec]  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tables, specs,) = _coconut.data_field_getters(2)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)

    @_coconut_tco  #241 (line in Coconut source)
    def __call__(self, tokens: _coconut.typing.Iterable[T.Any]) -> GLRResult:  #241 (line in Coconut source)
        return _coconut_tail_call_of(self.ambiguous)(  #241 (line in Coconut source)
            [[t,] for t in tokens])  #242 (line in Coconut source)


    @_coconut_tco  #245 (line in Coconut source)
    def ambiguous(self, tokens: _coconut.typing.Iterable[_coconut.typing.Sequence[T.Any]]) -> GLRResult:  #245 (line in Coconut source)
        """A parser of what could be any of a few tokens at each place."""  #246 (line in Coconut source)
        return _coconut_tail_call_of(_read)(self, list(tokens), 0, {0: {}}, [])  #247 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def info(self) -> str:  #249 (line in Coconut source)
        """The grammar, and what each state does, where a few things can be done for a token."""  #250 (line in Coconut source)
        return _coconut_tail_call_of(info)(self.tables)  #251 (line in Coconut source)


    def __repr__(self) -> str:  #253 (line in Coconut source)
        return f"<GLRParser with {len(self.tables.states)} states>"  #253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tables', 'specs'))  #253 (line in Coconut source)

def glr(  #256 (line in Coconut source)
    tokens: T.Mapping[str, T.Any],  #257 (line in Coconut source)
    rules: Rules,  #258 (line in Coconut source)
    start: _coconut.typing.Optional[str]=None,  #259 (line in Coconut source)
    precedence: _coconut.typing.Sequence[Precedence]=()  #260 (line in Coconut source)
    ) -> GLRParser:  #261 (line in Coconut source)
    """
    happy --glr
    """  #264 (line in Coconut source)
    _coconut_where_grammar_0 = toGrammar(  #266 (line in Coconut source)
        tokens, rules, [] if start is None else [start,], precedence, False)  #267 (line in Coconut source)


    return GLRParser(genTables(_coconut_where_grammar_0), _specs(_coconut_where_grammar_0.tokens, tokens))  #265 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(glr)  #256 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _read(  #271 (line in Coconut source)
    p: GLRParser,  #272 (line in Coconut source)
    tokens: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]],  #273 (line in Coconut source)
    i: int,  #274 (line in Coconut source)
    table: T.Mapping[int, T.Any],  #275 (line in Coconut source)
    seen: T.Any  #276 (line in Coconut source)
    ) -> GLRResult:  #277 (line in Coconut source)
    """
    doActions :: [FStack] -> Tokens -> PM (Either Tokens [FStack])
    -- seen is what there's been, in pairs that end with an empty list
    """  #281 (line in Coconut source)
    while True:  #271 (line in Coconut source)
        _coconut_where_t_0 = p.tables  #289 (line in Coconut source)
        _coconut_where_at_end_0 = i == len(tokens)  #290 (line in Coconut source)
        _coconut_where_here_1 = [(EOF, None, 0),] if _coconut_where_at_end_0 else [  #291 (line in Coconut source)
            (s.kind, found[0], j)  #292 (line in Coconut source)
            for j, x in enumerate(tokens[i])  #293 (line in Coconut source)
            for s in p.specs for found in [s.test(x),] if found is not None]  #294 (line in Coconut source)
        _coconut_where_levels_0 = {kind: _reduced(_coconut_where_t_0, _Level(i, kind, table)) for kind, _, _ in _coconut_where_here_1}  #296 (line in Coconut source)
        _coconut_where_shifted_0 = [  #297 (line in Coconut source)
            (a.state, (Node(i, i + 1, kind, j), (i, kind, state)), level)  #298 (line in Coconut source)
            for kind, _, j in  #299 (line in Coconut source)
            _coconut_where_here_1 for level in [_coconut_where_levels_0[kind][0],]  #300 (line in Coconut source)
            for state in level.table  #301 (line in Coconut source)
            for a in _options(_coconut_where_t_0, state, kind)  #302 (line in Coconut source)
            if (isinstance)(a, Shift)]  #303 (line in Coconut source)
        _coconut_where_roots_0 = [  #305 (line in Coconut source)
            node  #306 (line in Coconut source)
            for level, _ in _coconut_where_levels_0.values()  #307 (line in Coconut source)
            for state, below in level.table.items()  #308 (line in Coconut source)
            if Accept() in _options(_coconut_where_t_0, state, level.kind)  #309 (line in Coconut source)
            for node, _ in below]  #310 (line in Coconut source)
        _coconut_where_now_0 = (  #312 (line in Coconut source)
            [branch for _, branches in _coconut_where_levels_0.values() for branch in branches],  #313 (line in Coconut source)
            {Node(i, i + 1, kind, j): x for kind, x, j in _coconut_where_here_1},  #314 (line in Coconut source)
            seen)  #315 (line in Coconut source)


        if _coconut_where_at_end_0:  #283 (line in Coconut source)
            return (ParseOK(_coconut_where_roots_0[0], _forest(_coconut_where_t_0, _coconut_where_now_0)) if _coconut_where_roots_0 else ParseEOF(_forest(_coconut_where_t_0, _coconut_where_now_0)))  #283 (line in Coconut source)
        if not _coconut_where_shifted_0:  #285 (line in Coconut source)
            return ParseError(tokens[i:], _forest(_coconut_where_t_0, _coconut_where_now_0))  #285 (line in Coconut source)
        try:  #287 (line in Coconut source)
            _coconut_tre_check_0 = _read is _coconut_recursive_func_2  #287 (line in Coconut source)
        except _coconut.NameError:  #287 (line in Coconut source)
            _coconut_tre_check_0 = False  #287 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #287 (line in Coconut source)
            (p, tokens, i, table, seen,) = (p, tokens, i + 1, _joined({}, _coconut_where_shifted_0), _coconut_where_now_0,)  #287 (line in Coconut source)
            continue  #287 (line in Coconut source)
        else:  #287 (line in Coconut source)
            return _coconut_tail_call_of(_read)(p, tokens, i + 1, _joined({}, _coconut_where_shifted_0), _coconut_where_now_0)  #287 (line in Coconut source)
        return None  #271 (line in Coconut source)

_coconut_recursive_func_2 = _read  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #271 (line in Coconut source)


def _forest(t: Tables, seen: T.Any) -> Forest:  #319 (line in Coconut source)
    _coconut_where_steps_0 = [*takewhile((lambda s: s != []), iterate(lambda s: s[2] if s else [], seen)),][::-1]  #326 (line in Coconut source)


    return Forest(  #319 (line in Coconut source)
        {node: list(dict.fromkeys(bs)) for node, bs in collectby(  #320 (line in Coconut source)
            _coconut.operator.itemgetter((0)), flatten(map(_coconut.operator.itemgetter((0)), _coconut_where_steps_0)), value_func=_coconut.operator.itemgetter((1))  #321 (line in Coconut source)
        ).items()},  #322 (line in Coconut source)
        {node: x for s in _coconut_where_steps_0 for node, x in s[1].items()},  #323 (line in Coconut source)
        [(p.given, p.action) for p in t.grammar.productions])  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forest)  #319 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "Node",  #330 (line in Coconut source)
    "Branch",  #331 (line in Coconut source)
    "Forest",  #332 (line in Coconut source)
    "GLRResult",  #333 (line in Coconut source)
    "ParseOK",  #334 (line in Coconut source)
    "ParseError",  #335 (line in Coconut source)
    "ParseEOF",  #336 (line in Coconut source)
    "GLRParser",  #337 (line in Coconut source)
    "glr"]  #338 (line in Coconut source)
