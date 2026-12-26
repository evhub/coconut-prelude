#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7a3829c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Combinators/Expr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Combinators.Expr (the parser-combinators package): parsers of
expressions from tables of operators, for any monad with <|>.

makeExprParser(term, table) parses expressions over term. The table is a
list of precedence levels, tightest first, each a list of operators whose
parser gives the function to apply:

    from prelude.Text.Megaparsec import *
    from prelude.Text.Megaparsec.Char import space
    import prelude.Text.Megaparsec.Char.Lexer as L

    symbol = L.symbol$(space)
    number = L.lexeme(space, L.decimal)

    def binary(name, f) = InfixL(symbol(name) |> fmap$(const(f)))

    term = lazy(() => between(symbol("("), symbol(")"), expr) <|> number)
    expr = makeExprParser(term, [
        [Prefix(symbol("-") |> fmap$(const((-)))), Prefix(symbol("+") |> fmap$(const(ident)))],
        [binary("*", (*)), binary("/", (//))],
        [binary("+", (+)), binary("-", (-))],
    ])
    parseMaybe(expr, "1 + 2 * -(3 - 5)") == Just(5)

As in Haskell, only one prefix and one postfix operator can apply to a term
(so --1 isn't an expression above): to allow more, parse a run of them as
one operator, with Prefix(foldr1(dot) <$> some(op)).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)

from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.classes import bind  #33 (line in Coconut source)
from prelude.base.classes import alt  #33 (line in Coconut source)
from prelude.Control.Monad.Combinators import choice  #34 (line in Coconut source)
from prelude.Control.Monad.Combinators import option  #34 (line in Coconut source)


class _coconut_union_Operator(_coconut.union_base):  #37 (line in Coconut source)
    """
    data Operator m a = InfixN (m (a -> a -> a))            -- non-associative
                      | InfixL (m (a -> a -> a))            -- left-associative
                      | InfixR (m (a -> a -> a))            -- right-associative
                      | Prefix (m (a -> a))
                      | Postfix (m (a -> a))
                      | TernR (m (m (a -> a -> a -> a)))    -- right-associative ternary
    -- TernR's parser gives the parser of the second separator, as in
    --  TernR(symbol("?") |> fmap$(const(symbol(":") |> fmap$(const(If)))))
    """  #47 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[InfixN], _coconut.typing.Type[InfixL], _coconut.typing.Type[InfixR], _coconut.typing.Type[Prefix], _coconut.typing.Type[Postfix], _coconut.typing.Type[TernR]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Operator]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('InfixN', 'InfixL', 'InfixR', 'Prefix', 'Postfix', 'TernR')  #37 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Operator = _coconut.class_named(_coconut_py_str('Operator'))(_coconut_union_Operator)  #37 (line in Coconut source)
class InfixN(_coconut_union_Operator, _coconut.NamedTuple("InfixN", [("op", 'T.Any')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('op',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        op: T.Any  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #48 (line in Coconut source)
class InfixL(_coconut_union_Operator, _coconut.NamedTuple("InfixL", [("op", 'T.Any')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('op',)  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        op: T.Any  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #49 (line in Coconut source)
class InfixR(_coconut_union_Operator, _coconut.NamedTuple("InfixR", [("op", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('op',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        op: T.Any  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #50 (line in Coconut source)
class Prefix(_coconut_union_Operator, _coconut.NamedTuple("Prefix", [("op", 'T.Any')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('op',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        op: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #51 (line in Coconut source)
class Postfix(_coconut_union_Operator, _coconut.NamedTuple("Postfix", [("op", 'T.Any')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('op',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        op: T.Any  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #52 (line in Coconut source)
class TernR(_coconut_union_Operator, _coconut.NamedTuple("TernR", [("op", 'T.Any')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('op',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        op: T.Any  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op',))  #53 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    Operator = InfixN | InfixL | InfixR | Prefix | Postfix | TernR  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_Operator.__union_variants__ = (InfixN, InfixL, InfixR, Prefix, Postfix, TernR)  #37 (line in Coconut source)
    _coconut_union_Operator.__union__ = _coconut_union_Operator  #37 (line in Coconut source)
    Operator = _coconut_union_Operator  #37 (line in Coconut source)

def makeExprParser(term: T.Any, table: _coconut.typing.Iterable[_coconut.typing.Iterable[Operator]]) -> T.Any:  #56 (line in Coconut source)
    """
    makeExprParser :: MonadPlus m => m a -> [[Operator m a]] -> m a
    """  #59 (line in Coconut source)
    return reduce(_add_level, table, term)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeExprParser)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _add_level(term: T.Any, operators: _coconut.typing.Iterable[Operator]) -> T.Any:  #63 (line in Coconut source)
    _coconut_where_ops_0 = tuple(operators)  #65 (line in Coconut source)
    def _coconut_where_parsers_0(kind):  #66 (line in Coconut source)
        return [o.op for o in _coconut_where_ops_0 if (isinstance)(o, kind)]  #66 (line in Coconut source)

    _coconut_where_signed_0 = _with_signs(_coconut_where_parsers_0(Prefix), _coconut_where_parsers_0(Postfix), term)  #67 (line in Coconut source)
    _coconut_where_infixes_0 = [  #68 (line in Coconut source)
        _coconut_partial(make, choice(found), _coconut_where_signed_0)  #69 (line in Coconut source)
        for kind, make in _infix_kinds  #70 (line in Coconut source)
        for found in (_coconut_where_parsers_0(kind),)  #71 (line in Coconut source)
        if found]  #72 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_coconut_where_signed_0, (lambda x: reduce(alt, [f(x) for f in _coconut_where_infixes_0] + [pure(x),])))  #64 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_level)  #63 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _with_signs(  #76 (line in Coconut source)
    prefixes: T.List[T.Any],  #77 (line in Coconut source)
    postfixes: T.List[T.Any],  #78 (line in Coconut source)
    term: T.Any  #79 (line in Coconut source)
    ) -> T.Any:  #80 (line in Coconut source)
    """A term, with at most one of prefixes before it and of postfixes after it."""  #81 (line in Coconut source)
    _coconut_where_before_0 = option(ident, choice(prefixes))  #87 (line in Coconut source)

    @_coconut_tco  #89 (line in Coconut source)
    def _coconut_where_after_0(x):  #90 (line in Coconut source)
        if postfixes:  #90 (line in Coconut source)
            return _coconut_tail_call_of(option)(x, (fmap)(lambda f: f(x), choice(postfixes)))  #90 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #90 (line in Coconut source)



    if prefixes:  #84 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_coconut_where_before_0, (lambda pre: (bind)(term, (lambda x: _coconut_where_after_0(pre(x))))))  #83 (line in Coconut source)
    return _coconut_tail_call_of((bind))(term, _coconut_where_after_0)  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_signs)  #76 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _infix_n(op: T.Any, p: T.Any, x: T.Any) -> T.Any:  #94 (line in Coconut source)
    return _coconut_tail_call_of((bind))(op, (lambda f: (fmap)(lambda y: f(x, y), p)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix_n)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _infix_l(op: T.Any, p: T.Any, x: T.Any) -> T.Any:  #98 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_infix_n(op, p, x), (lambda r: (alt)(_infix_l(op, p, r), pure(r))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix_l)  #98 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _infix_r(op: T.Any, p: T.Any, x: T.Any) -> T.Any:  #102 (line in Coconut source)
    return _coconut_tail_call_of((bind))(op, (lambda f: (fmap)(lambda y: f(x, y), (bind)(p, _coconut_partial(_more, _coconut_partial(_infix_r, op, p))))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_infix_r)  #102 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _tern_r(op: T.Any, p: T.Any, x: T.Any) -> T.Any:  #106 (line in Coconut source)
    _coconut_where_operand_0 = (bind)(p, _coconut_partial(_more, _coconut_partial(_tern_r, op, p)))  #112 (line in Coconut source)


    return _coconut_tail_call_of((bind))(op,  #107 (line in Coconut source)
        (lambda then: (bind)(  #108 (line in Coconut source)
            _coconut_where_operand_0, (lambda y: (bind)(then, (lambda f: (fmap)(lambda z: f(x, y, z), _coconut_where_operand_0)))))))  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tern_r)  #106 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _more(rest: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #115 (line in Coconut source)
    return _coconut_tail_call_of((alt))(rest(x), pure(x))  #115 (line in Coconut source)


# (tried in this order at each level, as in parser-combinators)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more)  #115 (line in Coconut source)


_infix_kinds: T.Any = (  #119 (line in Coconut source)
    (InfixR, _infix_r), (InfixL, _infix_l), (InfixN, _infix_n), (TernR, _tern_r))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


__all__ = [  #124 (line in Coconut source)
    "InfixN",  #125 (line in Coconut source)
    "InfixL",  #126 (line in Coconut source)
    "InfixR",  #127 (line in Coconut source)
    "Prefix",  #128 (line in Coconut source)
    "Postfix",  #129 (line in Coconut source)
    "TernR",  #130 (line in Coconut source)
    "makeExprParser",  #131 (line in Coconut source)
    "Operator"]  #132 (line in Coconut source)
