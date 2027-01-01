#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x61305590

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Text/Earley/Mixfix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Earley.Mixfix: expressions whose operators can have their operands
anywhere, such as if_then_else_ or _[_], with precedences that can be known
only when the program runs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.foldable import sequenceA  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Text.Earley.Grammar import Grammar  #12 (line in Coconut source)
from prelude.Text.Earley.Grammar import Prod  #12 (line in Coconut source)
from prelude.Text.Earley.Grammar import alts  #12 (line in Coconut source)
from prelude.Text.Earley.Grammar import asProd  #12 (line in Coconut source)
from prelude.Text.Earley.Grammar import nonterminal  #12 (line in Coconut source)


class _coconut_union_Associativity(_coconut.union_base):  #15 (line in Coconut source)
    """
    data Associativity = LeftAssoc | NonAssoc | RightAssoc
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LeftAssoc], _coconut.typing.Type[NonAssoc], _coconut.typing.Type[RightAssoc]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Associativity]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('LeftAssoc', 'NonAssoc', 'RightAssoc')  #15 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Associativity = _coconut.class_named(_coconut_py_str('Associativity'))(_coconut_union_Associativity)  #15 (line in Coconut source)
class LeftAssoc(_coconut_union_Associativity, _coconut.collections.namedtuple("LeftAssoc", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)

class NonAssoc(_coconut_union_Associativity, _coconut.collections.namedtuple("NonAssoc", ()), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ()  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)

class RightAssoc(_coconut_union_Associativity, _coconut.collections.namedtuple("RightAssoc", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)



#: type Holey a = [Maybe a] -- an identifier's parts, with Nothing for its holes
if TYPE_CHECKING:  #15 (line in Coconut source)
    Associativity: _coconut.typing.TypeAlias = LeftAssoc | NonAssoc | RightAssoc  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Associativity.__union_variants__ = (LeftAssoc, NonAssoc, RightAssoc)  #15 (line in Coconut source)
    _coconut_union_Associativity.__union__ = _coconut_union_Associativity  #15 (line in Coconut source)
    Associativity = _coconut_union_Associativity  #15 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    Holey = _coconut.TypeAliasType("Holey", 'T.List[Maybe[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    Holey = _coconut_type_alias('Holey', 'T.List[Maybe[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #25 (line in Coconut source)



@_coconut_tco  #28 (line in Coconut source)
def mixfixExpression(  #28 (line in Coconut source)
    table: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Holey[Prod], Associativity])]],  #29 (line in Coconut source)
    atom: Prod,  #30 (line in Coconut source)
    app: _coconut.typing.Callable[[Holey[T.Any], T.List[T.Any]], T.Any]  #31 (line in Coconut source)
    ) -> Grammar[Prod]:  #32 (line in Coconut source)
    """
    mixfixExpression :: [[(Holey (Prod r e t ident), Associativity)]] -> Prod r e t expr
      -> (Holey ident -> [expr] -> expr) -> Grammar r (Prod r e t expr)
    -- the expressions made of these identifiers, whose rows begin with those
    --  that bind the least; of atoms, such as variables, and expressions in
    --  parentheses; and with app to put an identifier and its operands
    --  together. What the holes at an identifier's ends can be is up to its
    --  associativity, and what's in the others can be anything
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(mixfixExpressionSeparate)(  #42 (line in Coconut source)
        [[(holey, assoc, app) for holey, assoc in row] for row in table], atom)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixfixExpression)  #28 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def mixfixExpressionSeparate(  #47 (line in Coconut source)
    table: _coconut.typing.Sequence[_coconut.typing.Sequence[(_coconut.typing.Tuple[Holey[Prod], Associativity, _coconut.typing.Callable[[Holey[T.Any], T.List[T.Any]], T.Any]])]],  #48 (line in Coconut source)
    atom: Prod  #49 (line in Coconut source)
    ) -> Grammar[Prod]:  #50 (line in Coconut source)
    """
    mixfixExpressionSeparate ::
      [[(Holey (Prod r e t ident), Associativity, Holey ident -> [expr] -> expr)]]
      -> Prod r e t expr -> Grammar r (Prod r e t expr)
    -- with a function for each of the identifiers
    """  #56 (line in Coconut source)

    def level(row: T.Any, tighter: Prod) -> Prod:  #58 (line in Coconut source)
        same = nonterminal(  #59 (line in Coconut source)
            lambda: alts([tighter, *(identifier(same, tighter, *entry) for entry in row)]))  #60 (line in Coconut source)
        return same  #62 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(level, None, lambda: {"T": lambda: T, "Prod": lambda: Prod})  #58 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def identifier(  #64 (line in Coconut source)
        same: Prod,  #65 (line in Coconut source)
        tighter: Prod,  #66 (line in Coconut source)
        holey: T.Any,  #67 (line in Coconut source)
        assoc: Associativity,  #68 (line in Coconut source)
        func: T.Any  #69 (line in Coconut source)
        ) -> Prod:  #70 (line in Coconut source)
        first = tighter if assoc == RightAssoc() else same  #71 (line in Coconut source)
        last = tighter if assoc == LeftAssoc() else same  #72 (line in Coconut source)
        parts = list(holey)  #73 (line in Coconut source)
        begins = (  #74 (line in Coconut source)
            (len)(  #78 (line in Coconut source)
            (list)(  #77 (line in Coconut source)
            (takewhile)(_coconut_partial((_coconut.operator.eq), nothing), parts))))  #76 (line in Coconut source)
        # (an identifier of nothing but holes has only those at the beginning)
        ends = len(parts) - len(list(takewhile(_coconut_partial((_coconut.operator.eq), nothing), reversed(parts))))  #81 (line in Coconut source)
        found = [  #82 (line in Coconut source)
            part.x.__fmap__(Just) if (isinstance)(part, Just)  #83 (line in Coconut source)
            else (first if i < begins else last if i >= ends else whole).__fmap__(Hole)  #84 (line in Coconut source)
            for i, part in enumerate(parts)]  #85 (line in Coconut source)
        return _coconut_tail_call_of(asProd(sequenceA(found) if found else pure([])).__fmap__)(lambda xs: func(  #87 (line in Coconut source)
            [nothing if (_coconut.isinstance)(x, Hole) else x for x in xs],  #88 (line in Coconut source)
            [x.operand for x in xs if (_coconut.isinstance)(x, Hole)]))  #89 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(identifier, None, lambda: {"Prod": lambda: Prod,  #64 (line in Coconut source)
        "T": lambda: T,  #67 (line in Coconut source)
        "Associativity": lambda: Associativity})  #68 (line in Coconut source)


    whole = nonterminal(  #92 (line in Coconut source)
        lambda: reduce(  #93 (line in Coconut source)
            lambda tighter, row: level(row, tighter), reversed(table), asProd(atom)))  #94 (line in Coconut source)
    return _coconut_tail_call_of(Grammar)(whole)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mixfixExpressionSeparate)  #47 (line in Coconut source)


class Hole(_coconut.NamedTuple("Hole", [("operand", 'T.Any')])):  #100 (line in Coconut source)
    """What's in a hole."""  #101 (line in Coconut source)


    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('operand',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        operand: T.Any  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (operand,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('operand',))  #100 (line in Coconut source)

__all__ = [  #104 (line in Coconut source)
    "Associativity",  #105 (line in Coconut source)
    "mixfixExpression",  #106 (line in Coconut source)
    "mixfixExpressionSeparate",  #107 (line in Coconut source)
    "Hole",  #108 (line in Coconut source)
    "Holey",  #109 (line in Coconut source)
    "LeftAssoc",  #110 (line in Coconut source)
    "NonAssoc",  #111 (line in Coconut source)
    "RightAssoc"]  #112 (line in Coconut source)
