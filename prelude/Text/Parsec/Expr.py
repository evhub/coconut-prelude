#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcdf02c43

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Text/Parsec/Expr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec.Expr: expression parsers from operator tables.

buildExpressionParser(table, term) parses expressions over term with the
operators in table, a list of precedence levels (tightest first), each a
list of Infix(op, assoc), Prefix(op), and Postfix(op) operators whose op
parser returns the function to apply:

    from prelude.Text.Parsec import *
    from prelude.Text.Parsec.Expr import *
    from prelude import operator <$>, operator *>, operator <*, operator <|>, pure, Right

    def symbol(s) = string(s) <* spaces
    def binary(s, f, assoc) = Infix(symbol(s) *> pure(f), assoc)

    table = [
        [Prefix(symbol("-") *> pure((-)))],
        [binary("*", (*), AssocLeft()), binary("/", (/), AssocLeft())],
        [binary("+", (+), AssocLeft()), binary("-", (-), AssocLeft())],
    ]
    expr = buildExpressionParser(table, lazy(() => term))
    number = ("".join ..> int) <$> many1(digit) <* spaces
    term = between(symbol("("), symbol(")"), expr) <|> number

    parse(expr, "", "1 + 2 * -3") == Right(-5)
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #31 (line in Coconut source)
from prelude.Text.Parsec import asParsec  #31 (line in Coconut source)
from prelude.Text.Parsec import choice  #31 (line in Coconut source)
from prelude.Text.Parsec import label  #31 (line in Coconut source)
from prelude.Text.Parsec import try_  #31 (line in Coconut source)
from prelude.Text.Parsec import parserFail  #31 (line in Coconut source)


class _coconut_union_Assoc(_coconut.union_base):  #34 (line in Coconut source)
    """
    data Assoc = AssocNone | AssocLeft | AssocRight
    """  #37 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AssocNone], _coconut.typing.Type[AssocLeft], _coconut.typing.Type[AssocRight]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Assoc]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('AssocNone', 'AssocLeft', 'AssocRight')  #34 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Assoc = _coconut.class_named(_coconut_py_str('Assoc'))(_coconut_union_Assoc)  #34 (line in Coconut source)
class AssocNone(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocNone", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class AssocLeft(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocLeft", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

class AssocRight(_coconut_union_Assoc, _coconut.collections.namedtuple("AssocRight", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)



if TYPE_CHECKING:  #34 (line in Coconut source)
    Assoc: _coconut.typing.TypeAlias = AssocNone | AssocLeft | AssocRight  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Assoc.__union_variants__ = (AssocNone, AssocLeft, AssocRight)  #34 (line in Coconut source)
    _coconut_union_Assoc.__union__ = _coconut_union_Assoc  #34 (line in Coconut source)
    Assoc = _coconut_union_Assoc  #34 (line in Coconut source)

class _coconut_union_Operator(_coconut.union_base):  #43 (line in Coconut source)
    """
    data Operator s u m a = Infix (ParsecT s u m (a -> a -> a)) Assoc
                          | Prefix (ParsecT s u m (a -> a))
                          | Postfix (ParsecT s u m (a -> a))
    """  #48 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    if TYPE_CHECKING:  #43 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Infix], _coconut.typing.Type[Prefix], _coconut.typing.Type[Postfix]], ...]]'  #43 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Operator]]'  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        _coconut_union_variants = ('Infix', 'Prefix', 'Postfix')  #43 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Operator = _coconut.class_named(_coconut_py_str('Operator'))(_coconut_union_Operator)  #43 (line in Coconut source)
class Infix(_coconut_union_Operator, _coconut.NamedTuple("Infix", [("op", 'T.Any'), ("assoc", 'Assoc')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('op', 'assoc')  #49 (line in Coconut source)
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
        assoc: Assoc  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, assoc,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'assoc'))  #49 (line in Coconut source)
class Prefix(_coconut_union_Operator, _coconut.NamedTuple("Prefix", [("op", 'T.Any')]), _coconut.union_variant):  #50 (line in Coconut source)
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
class Postfix(_coconut_union_Operator, _coconut.NamedTuple("Postfix", [("op", 'T.Any')]), _coconut.union_variant):  #51 (line in Coconut source)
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


if TYPE_CHECKING:  #43 (line in Coconut source)
    Operator: _coconut.typing.TypeAlias = Infix | Prefix | Postfix  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _coconut_union_Operator.__union_variants__ = (Infix, Prefix, Postfix)  #43 (line in Coconut source)
    _coconut_union_Operator.__union__ = _coconut_union_Operator  #43 (line in Coconut source)
    Operator = _coconut_union_Operator  #43 (line in Coconut source)

if TYPE_CHECKING:  #54 (line in Coconut source)
    OperatorTable = _coconut.TypeAliasType("OperatorTable", 'T.List[T.List[Operator]]')  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    OperatorTable = _coconut_type_alias('OperatorTable', 'T.List[T.List[Operator]]', _coconut.globals())  #54 (line in Coconut source)



def buildExpressionParser(table: _coconut.typing.Iterable[_coconut.typing.Iterable[Operator]], term: T.Any) -> Parsec:  #57 (line in Coconut source)
    """
    buildExpressionParser :: OperatorTable s u m a -> ParsecT s u m a -> ParsecT s u m a
    """  #60 (line in Coconut source)
    return reduce(_make_level, table, asParsec(term))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildExpressionParser)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _make_level(term: Parsec, ops: _coconut.typing.Iterable[Operator]) -> Parsec:  #64 (line in Coconut source)
    _coconut_where_ops_list_0 = list(ops)  #68 (line in Coconut source)
    _coconut_where_rassoc_0 = [  #69 (line in Coconut source)
        op.op  #70 (line in Coconut source)
        for op in  #71 (line in Coconut source)
        _coconut_where_ops_list_0 if (_coconut.isinstance)(op, Infix) and (_coconut.isinstance)(op.assoc, AssocRight)]  #72 (line in Coconut source)
    _coconut_where_lassoc_0 = [  #74 (line in Coconut source)
        op.op  #75 (line in Coconut source)
        for op in  #76 (line in Coconut source)
        _coconut_where_ops_list_0 if (_coconut.isinstance)(op, Infix) and (_coconut.isinstance)(op.assoc, AssocLeft)]  #77 (line in Coconut source)
    _coconut_where_nassoc_0 = [  #79 (line in Coconut source)
        op.op  #80 (line in Coconut source)
        for op in  #81 (line in Coconut source)
        _coconut_where_ops_list_0 if (_coconut.isinstance)(op, Infix) and (_coconut.isinstance)(op.assoc, AssocNone)]  #82 (line in Coconut source)
    _coconut_where_prefix_0 = [op.op for op in _coconut_where_ops_list_0 if (_coconut.isinstance)(op, Prefix)]  #84 (line in Coconut source)
    _coconut_where_postfix_0 = [op.op for op in _coconut_where_ops_list_0 if (_coconut.isinstance)(op, Postfix)]  #85 (line in Coconut source)
    _coconut_where_rassocOp_0 = choice(_coconut_where_rassoc_0)  #86 (line in Coconut source)
    _coconut_where_lassocOp_0 = choice(_coconut_where_lassoc_0)  #87 (line in Coconut source)
    _coconut_where_nassocOp_0 = choice(_coconut_where_nassoc_0)  #88 (line in Coconut source)
    _coconut_where_prefixOp_0 = label(choice(_coconut_where_prefix_0), "")  #89 (line in Coconut source)
    _coconut_where_postfixOp_0 = label(choice(_coconut_where_postfix_0), "")  #90 (line in Coconut source)
    _coconut_where_ret_0 = _coconut_base_compose(pure, (asParsec, 0, False))  #91 (line in Coconut source)
    _coconut_where_ambiguousRight_0 = _ambiguous("right", _coconut_where_rassocOp_0)  #92 (line in Coconut source)
    _coconut_where_ambiguousLeft_0 = _ambiguous("left", _coconut_where_lassocOp_0)  #93 (line in Coconut source)
    _coconut_where_ambiguousNon_0 = _ambiguous("non", _coconut_where_nassocOp_0)  #94 (line in Coconut source)
    _coconut_where_prefixP_0 = (_alt)(_coconut_where_prefixOp_0, _coconut_where_ret_0(ident))  #95 (line in Coconut source)
    _coconut_where_postfixP_0 = (_alt)(_coconut_where_postfixOp_0, _coconut_where_ret_0(ident))  #96 (line in Coconut source)
    _coconut_where_termP_0 = (_bind)(  #97 (line in Coconut source)
        _coconut_where_prefixP_0, (lambda pre: (_bind)(term,  #98 (line in Coconut source)
            (lambda x: (_bind)(_coconut_where_postfixP_0, (lambda post: _coconut_where_ret_0(post(pre(x)))))))))  #99 (line in Coconut source)
    _coconut_where_rassocP_0 = (  #102 (line in Coconut source)
        lambda x:  #103 (line in Coconut source)
        (_alt)((_alt)(  #106 (line in Coconut source)
            ((_bind)(_coconut_where_rassocOp_0, (lambda f: (_bind)((_bind)(_coconut_where_termP_0, _coconut_where_rassocP1_0), (lambda y: _coconut_where_ret_0(f(x, y))))))), _coconut_where_ambiguousLeft_0), _coconut_where_ambiguousNon_0))  #105 (line in Coconut source)
    _coconut_where_rassocP1_0 = (lambda x: (_alt)(_coconut_where_rassocP_0(x), _coconut_where_ret_0(x)))  #108 (line in Coconut source)
    _coconut_where_lassocP_0 = (  #109 (line in Coconut source)
        lambda x:  #110 (line in Coconut source)
        (_alt)((_alt)(  #112 (line in Coconut source)
            ((_bind)(_coconut_where_lassocOp_0, (lambda f: (_bind)(_coconut_where_termP_0, (lambda y: _coconut_where_lassocP1_0(f(x, y))))))), _coconut_where_ambiguousRight_0), _coconut_where_ambiguousNon_0))  #111 (line in Coconut source)
    _coconut_where_lassocP1_0 = (lambda x: (_alt)(_coconut_where_lassocP_0(x), _coconut_where_ret_0(x)))  #114 (line in Coconut source)
    _coconut_where_nassocP_0 = (  #115 (line in Coconut source)
        lambda x: (_bind)(  #116 (line in Coconut source)
            _coconut_where_nassocOp_0, (lambda f: (_bind)(  #117 (line in Coconut source)
                _coconut_where_termP_0, (lambda y: (_alt)((_alt)((_alt)(_coconut_where_ambiguousRight_0, _coconut_where_ambiguousLeft_0), _coconut_where_ambiguousNon_0), _coconut_where_ret_0(  #118 (line in Coconut source)
                    f(x, y))))))))  #119 (line in Coconut source)


    return _coconut_tail_call_of((label))(  #66 (line in Coconut source)
        (_bind)(_coconut_where_termP_0, (lambda x: (_alt)((_alt)((_alt)(_coconut_where_rassocP_0(x), _coconut_where_lassocP_0(x)), _coconut_where_nassocP_0(x)), _coconut_where_ret_0(x))))  #65 (line in Coconut source)
        , "operator")  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make_level)  #64 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def _bind(p: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Parsec:  #126 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__bind__)(func)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bind)  #126 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #130 (line in Coconut source)
    return _coconut_tail_call_of(asParsec(p).__alt__)(q)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _ambiguous(assoc: str, op: Parsec) -> Parsec:  #134 (line in Coconut source)
    return _coconut_tail_call_of(try_)(  #135 (line in Coconut source)
        (_bind)  #136 (line in Coconut source)
        (  #135 (line in Coconut source)
        op, (lambda _: parserFail(f"ambiguous use of a {assoc} associative operator"))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ambiguous)  #134 (line in Coconut source)


__all__ = [  #140 (line in Coconut source)
    "Assoc",  #141 (line in Coconut source)
    "AssocNone",  #142 (line in Coconut source)
    "AssocLeft",  #143 (line in Coconut source)
    "AssocRight",  #144 (line in Coconut source)
    "Operator",  #145 (line in Coconut source)
    "Infix",  #146 (line in Coconut source)
    "Prefix",  #147 (line in Coconut source)
    "Postfix",  #148 (line in Coconut source)
    "OperatorTable",  #149 (line in Coconut source)
    "buildExpressionParser"]  #150 (line in Coconut source)
