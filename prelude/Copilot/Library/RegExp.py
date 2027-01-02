#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8ed8896

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Copilot/Library/RegExp.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Copilot.Library.RegExp: regular expressions that a stream is matched with as it goes on.

What's in angle brackets is a value: "<1>+(<2>|<3>)*". Streams of bools have t and f (or
true and false, or 1 and 0), without brackets, and copilotRegexpB has names of streams of bools
there. A dot is any value; *, +, ?, |, and parentheses are as usual.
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.do_notation import do  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #13 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Copilot.Core import badUsage  #15 (line in Coconut source)
from prelude.Copilot.Language.Operators import false  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import mux  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import Stream  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import true  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U26_U26  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U2b_U2b  #16 (line in Coconut source)
from prelude.Copilot.Language.Operators import _coconut_op_U7c_U7c  #16 (line in Coconut source)
from prelude.Text.Parsec import between  #19 (line in Coconut source)
from prelude.Text.Parsec import chainl1  #19 (line in Coconut source)
from prelude.Text.Parsec import char  #19 (line in Coconut source)
from prelude.Text.Parsec import digit  #19 (line in Coconut source)
from prelude.Text.Parsec import eof  #19 (line in Coconut source)
from prelude.Text.Parsec import lazy  #19 (line in Coconut source)
from prelude.Text.Parsec import letter  #19 (line in Coconut source)
from prelude.Text.Parsec import many  #19 (line in Coconut source)
from prelude.Text.Parsec import many1  #19 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #19 (line in Coconut source)
from prelude.Text.Parsec import option  #19 (line in Coconut source)
from prelude.Text.Parsec import optional  #19 (line in Coconut source)
from prelude.Text.Parsec import parse  #19 (line in Coconut source)
from prelude.Text.Parsec import Parsec  #19 (line in Coconut source)
from prelude.Text.Parsec import string  #19 (line in Coconut source)


class _coconut_union__RegExp(_coconut.union_base):  #38 (line in Coconut source)
    """A regular expression, whose symbols have numbers once it's been read."""  #39 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Epsilon], _coconut.typing.Type[Symbol], _coconut.typing.Type[Or], _coconut.typing.Type[Concat], _coconut.typing.Type[Star]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__RegExp]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('Epsilon', 'Symbol', 'Or', 'Concat', 'Star')  #38 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__RegExp = _coconut.class_named(_coconut_py_str('_RegExp'))(_coconut_union__RegExp)  #38 (line in Coconut source)
class Epsilon(_coconut_union__RegExp, _coconut.collections.namedtuple("Epsilon", ()), _coconut.union_variant):  #40 (line in Coconut source)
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

class Symbol(_coconut_union__RegExp, _coconut.NamedTuple("Symbol", [("value", 'T.Any'), ("number", 'int')]), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('value', 'number')  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        value: T.Any  #41 (line in Coconut source)
        number: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, number,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'number'))  #41 (line in Coconut source)
class Or(_coconut_union__RegExp, _coconut.NamedTuple("Or", [("left", '_RegExp'), ("right", '_RegExp')]), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('left', 'right')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        left: _RegExp  #42 (line in Coconut source)
        right: _RegExp  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #42 (line in Coconut source)
class Concat(_coconut_union__RegExp, _coconut.NamedTuple("Concat", [("left", '_RegExp'), ("right", '_RegExp')]), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('left', 'right')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        left: _RegExp  #43 (line in Coconut source)
        right: _RegExp  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #43 (line in Coconut source)
class Star(_coconut_union__RegExp, _coconut.NamedTuple("Star", [("inner", '_RegExp')]), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('inner',)  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        inner: _RegExp  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inner,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inner',))  #44 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    _RegExp: _coconut.typing.TypeAlias = Epsilon | Symbol | Or | Concat | Star  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union__RegExp.__union_variants__ = (Epsilon, Symbol, Or, Concat, Star)  #38 (line in Coconut source)
    _coconut_union__RegExp.__union__ = _coconut_union__RegExp  #38 (line in Coconut source)
    _RegExp = _coconut_union__RegExp  #38 (line in Coconut source)

_ANY = object()  #47 (line in Coconut source)


# Reading them:


def _word(text: str) -> Parsec[T.Any]:  #53 (line in Coconut source)
    """A word in any case."""  #54 (line in Coconut source)
    return reduce(  #55 (line in Coconut source)
        (lambda p, c: p.__bind__(lambda _: (_coconut_op_U3c_U7c_U3e)(char(c), char(c.upper())))), text, pure(()))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _true_or_false() -> Parsec[T.Any]:  #60 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(((_as)(_word("t").__bind__(lambda _: optional(_word("rue"))), True)),  #61 (line in Coconut source)
        ((_as)(_word("f").__bind__(lambda _: optional(_word("alse"))), False))),  #62 (line in Coconut source)
        ((_as)(string("1"), True))),  #63 (line in Coconut source)
        ((_as)(string("0"), False)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_true_or_false)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _as(p: Parsec[T.Any], x: T.Any) -> Parsec[T.Any]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(p.__fmap__)(lambda _: x)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as)  #67 (line in Coconut source)


@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def _numeral() -> Parsec[int]:  #71 (line in Coconut source)
    sign = await option("", string("-"))  #72 (line in Coconut source)
    digits = await many1(digit)  #73 (line in Coconut source)
    return pure(int(sign + "".join(digits)))  #74 (line in Coconut source)



@do  #77 (line in Coconut source)
@_coconut_lazy_annotated  #78 (line in Coconut source)
async def _name() -> Parsec[str]:  #78 (line in Coconut source)
    start = await ((_coconut_op_U3c_U7c_U3e)(letter, char("_")))  #79 (line in Coconut source)
    rest = await many((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(letter, digit), char("_")))  #80 (line in Coconut source)
    return pure(start + "".join(rest))  #81 (line in Coconut source)



@_coconut_tco  #84 (line in Coconut source)
def _quoted(p: Parsec[T.Any]) -> Parsec[T.Any]:  #84 (line in Coconut source)
    return _coconut_tail_call_of(between)(char("<"), char(">"), p)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _regexp(symbol: Parsec[T.Any]) -> Parsec[_RegExp]:  #87 (line in Coconut source)
    return _coconut_tail_call_of(chainl1)(  #87 (line in Coconut source)
        _term(symbol), (_as)(char("|"), Or))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_regexp)  #87 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def _term(symbol: Parsec[T.Any]) -> Parsec[_RegExp]:  #92 (line in Coconut source)
    return _coconut_tail_call_of(many(_factor(symbol)).__fmap__)(  #93 (line in Coconut source)
        lambda parts: reduce(Concat, parts) if parts else Epsilon())  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_term)  #92 (line in Coconut source)


@do  #98 (line in Coconut source)
@_coconut_lazy_annotated  #99 (line in Coconut source)
async def _factor(symbol: Parsec[T.Any]) -> Parsec[_RegExp]:  #99 (line in Coconut source)
    inner = await ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #100 (line in Coconut source)
        between(char("("), char(")"), lazy(lambda: _regexp(symbol))),  #101 (line in Coconut source)
        ((_as)(char("."), Symbol(_ANY, 0)))),  #102 (line in Coconut source)
        symbol.__fmap__(lambda value: Symbol(value, 0))))  #103 (line in Coconut source)
    suffixes = await many(oneOf("*+?"))  #105 (line in Coconut source)
    return pure(reduce(_suffixed, suffixes, inner))  #106 (line in Coconut source)



if TYPE_CHECKING:  #109 (line in Coconut source)
    def _suffixed(inner: _RegExp, suffix: str) -> _RegExp:  #109 (line in Coconut source)

        if suffix == "*":  #111 (line in Coconut source)
            return Star(inner)  #111 (line in Coconut source)
        if suffix == "+":  #112 (line in Coconut source)
            return Concat(inner, Star(inner))  #112 (line in Coconut source)
        return Or(inner, Epsilon())  #113 (line in Coconut source)


# What's in them, as in Glushkov's construction of automata:


else:  #109 (line in Coconut source)
    @_coconut_match_params('2 inner, suffix', {"inner": '_RegExp', "suffix": 'str', "return": '_RegExp'})  #109 (line in Coconut source)
    def _suffixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inner" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                if _coconut_match_args[1] == "*":  #111 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_args[0]  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #111 (line in Coconut source)

                return Star(inner)  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inner" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                if _coconut_match_args[1] == "+":  #112 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_args[0]  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #112 (line in Coconut source)

                return Concat(inner, Star(inner))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("inner" not in _coconut_match_kwargs):  #113 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_args[0]  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #113 (line in Coconut source)

                return Or(inner, Epsilon())  #113 (line in Coconut source)






        if _coconut_match_check_0 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _suffixed', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    def _numbered(exp: _RegExp, n: int) -> (_coconut.typing.Tuple[_RegExp, int]):  #119 (line in Coconut source)
        """The expression with its symbols counted, and the next number."""  #119 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #119 (line in Coconut source)
            if _coconut.isinstance(exp, Symbol) or _coconut.isinstance(exp, Or) or _coconut.isinstance(exp, Concat) or _coconut.isinstance(exp, Star) or _coconut.isinstance(exp, Epsilon):  #119 (line in Coconut source)
                pass  #119 (line in Coconut source)
            else:  #119 (line in Coconut source)
                _coconut.match_must_be_total(exp)  #119 (line in Coconut source)
        if _coconut.isinstance(exp, Symbol):  #122 (line in Coconut source)
            value = exp.value  #122 (line in Coconut source)
            return (Symbol(value, n), n + 1)  #122 (line in Coconut source)
        if _coconut.isinstance(exp, Or):  #123 (line in Coconut source)
            _coconut_case_a_0 = exp.left  #123 (line in Coconut source)
            _coconut_case_b_0 = exp.right  #123 (line in Coconut source)
            _coconut_where_x_0, _coconut_where_between__0 = _numbered(_coconut_case_a_0, n)  #124 (line in Coconut source)
            _coconut_where_y_0, _coconut_where_end_0 = _numbered(_coconut_case_b_0, _coconut_where_between__0)  #125 (line in Coconut source)
            return (Or(_coconut_where_x_0, _coconut_where_y_0), _coconut_where_end_0)  #123 (line in Coconut source)

        if _coconut.isinstance(exp, Concat):  #126 (line in Coconut source)
            _coconut_case_a_1 = exp.left  #126 (line in Coconut source)
            _coconut_case_b_1 = exp.right  #126 (line in Coconut source)
            _coconut_where_x_1, _coconut_where_between__1 = _numbered(_coconut_case_a_1, n)  #127 (line in Coconut source)
            _coconut_where_y_1, _coconut_where_end_1 = _numbered(_coconut_case_b_1, _coconut_where_between__1)  #128 (line in Coconut source)
            return (Concat(_coconut_where_x_1, _coconut_where_y_1), _coconut_where_end_1)  #126 (line in Coconut source)

        if _coconut.isinstance(exp, Star):  #129 (line in Coconut source)
            _coconut_case_a_2 = exp.inner  #129 (line in Coconut source)
            _coconut_where_x_2, _coconut_where_end_2 = _numbered(_coconut_case_a_2, n)  #130 (line in Coconut source)
            return (Star(_coconut_where_x_2), _coconut_where_end_2)  #129 (line in Coconut source)

        if _coconut.isinstance(exp, Epsilon):  #131 (line in Coconut source)
            return (Epsilon(), n)  #131 (line in Coconut source)


        raise _coconut.NotImplementedError  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_match_params('1 exp, n', {"exp": '_RegExp', "n": 'int', "return": '(_coconut.typing.Tuple[_RegExp, int])'})  #119 (line in Coconut source)
    def _numbered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """The expression with its symbols counted, and the next number."""  #119 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Symbol):  #122 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Symbol and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, Symbol, 'Symbol', 2)  #122 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #122 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_2[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                value = _coconut_match_set_name_value  #122 (line in Coconut source)
                n = _coconut_match_set_name_n  #122 (line in Coconut source)

                return (Symbol(value, n), n + 1)  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Or):  #123 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Or and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, Or, 'Or', 2)  #123 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_4  #123 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_5[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[1]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                a = _coconut_match_set_name_a  #123 (line in Coconut source)
                b = _coconut_match_set_name_b  #123 (line in Coconut source)
                n = _coconut_match_set_name_n  #123 (line in Coconut source)

                _coconut_where_x_0, _coconut_where_between__0 = _numbered(a, n)  #124 (line in Coconut source)
                _coconut_where_y_0, _coconut_where_end_0 = _numbered(b, _coconut_where_between__0)  #125 (line in Coconut source)
                return (Or(_coconut_where_x_0, _coconut_where_y_0), _coconut_where_end_0)  #123 (line in Coconut source)


        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #126 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Concat):  #126 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Concat and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Concat, 'Concat', 2)  #126 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_7  #126 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_8[0]  #126 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_8[1]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                a = _coconut_match_set_name_a  #126 (line in Coconut source)
                b = _coconut_match_set_name_b  #126 (line in Coconut source)
                n = _coconut_match_set_name_n  #126 (line in Coconut source)

                _coconut_where_x_1, _coconut_where_between__1 = _numbered(a, n)  #127 (line in Coconut source)
                _coconut_where_y_1, _coconut_where_end_1 = _numbered(b, _coconut_where_between__1)  #128 (line in Coconut source)
                return (Concat(_coconut_where_x_1, _coconut_where_y_1), _coconut_where_end_1)  #126 (line in Coconut source)


        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Star):  #129 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Star and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, Star, 'Star', 1)  #129 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_10  #129 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                a = _coconut_match_set_name_a  #129 (line in Coconut source)
                n = _coconut_match_set_name_n  #129 (line in Coconut source)

                _coconut_where_x_2, _coconut_where_end_2 = _numbered(a, n)  #130 (line in Coconut source)
                return (Star(_coconut_where_x_2), _coconut_where_end_2)  #129 (line in Coconut source)


        if not _coconut_match_check_1:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Epsilon):  #131 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Epsilon and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Epsilon, 'Epsilon', 0)  #131 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_13  #131 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_1 = True  #131 (line in Coconut source)
            if _coconut_match_check_1:  #131 (line in Coconut source)
                n = _coconut_match_set_name_n  #131 (line in Coconut source)

                return (Epsilon(), n)  #131 (line in Coconut source)



        if _coconut_match_check_1 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _numbered', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def _has_epsilon(exp: _RegExp) -> bool:  #134 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #134 (line in Coconut source)
            if _coconut.isinstance(exp, Epsilon) or _coconut.isinstance(exp, Symbol) or _coconut.isinstance(exp, Or) or _coconut.isinstance(exp, Concat) or _coconut.isinstance(exp, Star):  #134 (line in Coconut source)
                pass  #134 (line in Coconut source)
            else:  #134 (line in Coconut source)
                _coconut.match_must_be_total(exp)  #134 (line in Coconut source)
        if _coconut.isinstance(exp, Epsilon):  #136 (line in Coconut source)
            return True  #136 (line in Coconut source)
        if _coconut.isinstance(exp, Symbol):  #137 (line in Coconut source)
            return False  #137 (line in Coconut source)
        if _coconut.isinstance(exp, Or):  #138 (line in Coconut source)
            _coconut_case_a_3 = exp.left  #138 (line in Coconut source)
            _coconut_case_b_2 = exp.right  #138 (line in Coconut source)
            return _has_epsilon(_coconut_case_a_3) or _has_epsilon(_coconut_case_b_2)  #138 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #139 (line in Coconut source)
            _coconut_case_a_4 = exp.left  #139 (line in Coconut source)
            _coconut_case_b_3 = exp.right  #139 (line in Coconut source)
            return _has_epsilon(_coconut_case_a_4) and _has_epsilon(_coconut_case_b_3)  #139 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #140 (line in Coconut source)
            return True  #140 (line in Coconut source)


        raise _coconut.NotImplementedError  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('1 exp', {"exp": '_RegExp', "return": 'bool'})  #134 (line in Coconut source)
    def _has_epsilon(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)

        while True:  #134 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #134 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
            if not _coconut_match_check_2:  #136 (line in Coconut source)
                if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Epsilon):  #136 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is Epsilon and _coconut.len(_coconut_match_temp_15) == 0 else _coconut_match_data_fields(_coconut_match_temp_15, Epsilon, 'Epsilon', 0)  #136 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_2 = True  #136 (line in Coconut source)
                if _coconut_match_check_2:  #136 (line in Coconut source)

                    return True  #136 (line in Coconut source)

            if not _coconut_match_check_2:  #137 (line in Coconut source)
                if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Symbol):  #137 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Symbol and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Symbol, 'Symbol', 2)  #137 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_2 = True  #137 (line in Coconut source)
                if _coconut_match_check_2:  #137 (line in Coconut source)

                    return False  #137 (line in Coconut source)

            if not _coconut_match_check_2:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Or):  #138 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Or and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, Or, 'Or', 2)  #138 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_20[0]  #138 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_20[1]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_2 = True  #138 (line in Coconut source)
                if _coconut_match_check_2:  #138 (line in Coconut source)
                    a = _coconut_match_set_name_a  #138 (line in Coconut source)
                    b = _coconut_match_set_name_b  #138 (line in Coconut source)

                    if TYPE_CHECKING:  #138 (line in Coconut source)
                        return _has_epsilon(a) or _has_epsilon(b)  #138 (line in Coconut source)
                    else:  #138 (line in Coconut source)
                        _coconut_tail_operand_0 = _has_epsilon(a)  #138 (line in Coconut source)
                        if _coconut_tail_operand_0:  #138 (line in Coconut source)
                            return _coconut_tail_operand_0  #138 (line in Coconut source)
                        try:  #138 (line in Coconut source)
                            _coconut_tre_check_0 = _has_epsilon is _coconut_recursive_func_0  #138 (line in Coconut source)
                        except _coconut.NameError:  #138 (line in Coconut source)
                            _coconut_tre_check_0 = False  #138 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #138 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #138 (line in Coconut source)
                            continue  #138 (line in Coconut source)
                        else:  #138 (line in Coconut source)
                            return _coconut_tail_call_of(_has_epsilon)(b)  #138 (line in Coconut source)


            if not _coconut_match_check_2:  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Concat):  #139 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Concat and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Concat, 'Concat', 2)  #139 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_22[0]  #139 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_22[1]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_2 = True  #139 (line in Coconut source)
                if _coconut_match_check_2:  #139 (line in Coconut source)
                    a = _coconut_match_set_name_a  #139 (line in Coconut source)
                    b = _coconut_match_set_name_b  #139 (line in Coconut source)

                    if TYPE_CHECKING:  #139 (line in Coconut source)
                        return _has_epsilon(a) and _has_epsilon(b)  #139 (line in Coconut source)
                    else:  #139 (line in Coconut source)
                        _coconut_tail_operand_0 = _has_epsilon(a)  #139 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #139 (line in Coconut source)
                            return _coconut_tail_operand_0  #139 (line in Coconut source)
                        try:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = _has_epsilon is _coconut_recursive_func_0  #139 (line in Coconut source)
                        except _coconut.NameError:  #139 (line in Coconut source)
                            _coconut_tre_check_0 = False  #139 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #139 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #139 (line in Coconut source)
                            continue  #139 (line in Coconut source)
                        else:  #139 (line in Coconut source)
                            return _coconut_tail_call_of(_has_epsilon)(b)  #139 (line in Coconut source)


            if not _coconut_match_check_2:  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Star):  #140 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Star and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, Star, 'Star', 1)  #140 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_2 = True  #140 (line in Coconut source)
                if _coconut_match_check_2:  #140 (line in Coconut source)

                    return True  #140 (line in Coconut source)



            if _coconut_match_check_2 is False:  #134 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _has_epsilon', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)
            return None  #134 (line in Coconut source)

    _coconut_recursive_func_0 = _has_epsilon  #134 (line in Coconut source)



if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _symbols(exp: _RegExp) -> T.List[Symbol]:  #143 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #143 (line in Coconut source)
            if _coconut.isinstance(exp, Symbol) or _coconut.isinstance(exp, Or) or _coconut.isinstance(exp, Concat) or _coconut.isinstance(exp, Star) or _coconut.isinstance(exp, Epsilon):  #143 (line in Coconut source)
                pass  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                _coconut.match_must_be_total(exp)  #143 (line in Coconut source)
        if _coconut.isinstance(exp, Symbol):  #145 (line in Coconut source)
            symbol = exp  #145 (line in Coconut source)
            return [symbol,]  #145 (line in Coconut source)
        if _coconut.isinstance(exp, Or):  #146 (line in Coconut source)
            _coconut_case_a_5 = exp.left  #146 (line in Coconut source)
            _coconut_case_b_4 = exp.right  #146 (line in Coconut source)
            return _symbols(_coconut_case_a_5) + _symbols(_coconut_case_b_4)  #146 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #147 (line in Coconut source)
            _coconut_case_a_6 = exp.left  #147 (line in Coconut source)
            _coconut_case_b_5 = exp.right  #147 (line in Coconut source)
            return _symbols(_coconut_case_a_6) + _symbols(_coconut_case_b_5)  #147 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #148 (line in Coconut source)
            _coconut_case_a_7 = exp.inner  #148 (line in Coconut source)
            return _symbols(_coconut_case_a_7)  #148 (line in Coconut source)
        if _coconut.isinstance(exp, Epsilon):  #149 (line in Coconut source)
            return []  #149 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 exp', {"exp": '_RegExp', "return": 'T.List[Symbol]'})  #143 (line in Coconut source)
    def _symbols(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        while True:  #143 (line in Coconut source)
            _coconut_match_check_3 = False  # type: _coconut.bool  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
            if not _coconut_match_check_3:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("symbol" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("symbol")  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Symbol):  #145 (line in Coconut source)
                        _coconut_match_set_name_symbol = _coconut_match_temp_25  #145 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Symbol and _coconut.len(_coconut_match_temp_25) == 2 else _coconut_match_data_fields(_coconut_match_temp_25, Symbol, 'Symbol', 2)  #145 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_3 = True  #145 (line in Coconut source)
                if _coconut_match_check_3:  #145 (line in Coconut source)
                    symbol = _coconut_match_set_name_symbol  #145 (line in Coconut source)

                    return [symbol,]  #145 (line in Coconut source)

            if not _coconut_match_check_3:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #146 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, Or):  #146 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Or and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, Or, 'Or', 2)  #146 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #146 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_28[0]  #146 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_28[1]  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_3 = True  #146 (line in Coconut source)
                if _coconut_match_check_3:  #146 (line in Coconut source)
                    a = _coconut_match_set_name_a  #146 (line in Coconut source)
                    b = _coconut_match_set_name_b  #146 (line in Coconut source)

                    return _symbols(a) + _symbols(b)  #146 (line in Coconut source)

            if not _coconut_match_check_3:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, Concat):  #147 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Concat and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Concat, 'Concat', 2)  #147 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_30[0]  #147 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_30[1]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_3 = True  #147 (line in Coconut source)
                if _coconut_match_check_3:  #147 (line in Coconut source)
                    a = _coconut_match_set_name_a  #147 (line in Coconut source)
                    b = _coconut_match_set_name_b  #147 (line in Coconut source)

                    return _symbols(a) + _symbols(b)  #147 (line in Coconut source)

            if not _coconut_match_check_3:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, Star):  #148 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is Star and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, Star, 'Star', 1)  #148 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #148 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_32[0]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_3 = True  #148 (line in Coconut source)
                if _coconut_match_check_3:  #148 (line in Coconut source)
                    a = _coconut_match_set_name_a  #148 (line in Coconut source)

                    try:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = _symbols is _coconut_recursive_func_1  #148 (line in Coconut source)
                    except _coconut.NameError:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = False  #148 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #148 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a,), {}  #148 (line in Coconut source)
                        continue  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        return _coconut_tail_call_of(_symbols)(a)  #148 (line in Coconut source)


            if not _coconut_match_check_3:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, Epsilon):  #149 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Epsilon and _coconut.len(_coconut_match_temp_33) == 0 else _coconut_match_data_fields(_coconut_match_temp_33, Epsilon, 'Epsilon', 0)  #149 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_3 = True  #149 (line in Coconut source)
                if _coconut_match_check_3:  #149 (line in Coconut source)

                    return []  #149 (line in Coconut source)



            if _coconut_match_check_3 is False:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _symbols', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            return None  #143 (line in Coconut source)

    _coconut_recursive_func_1 = _symbols  #143 (line in Coconut source)



if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _first(exp: _RegExp) -> T.FrozenSet[int]:  #152 (line in Coconut source)
        """The numbers of the symbols that a match can start with."""  #152 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #152 (line in Coconut source)
            if _coconut.isinstance(exp, Epsilon) or _coconut.isinstance(exp, Symbol) or _coconut.isinstance(exp, Or) or _coconut.isinstance(exp, Concat) or _coconut.isinstance(exp, Star):  #152 (line in Coconut source)
                pass  #152 (line in Coconut source)
            else:  #152 (line in Coconut source)
                _coconut.match_must_be_total(exp)  #152 (line in Coconut source)
        if _coconut.isinstance(exp, Epsilon):  #155 (line in Coconut source)
            return _coconut.frozenset()  #155 (line in Coconut source)
        if _coconut.isinstance(exp, Symbol):  #156 (line in Coconut source)
            n = exp.number  #156 (line in Coconut source)
            return _coconut.frozenset([n])  #156 (line in Coconut source)
        if _coconut.isinstance(exp, Or):  #157 (line in Coconut source)
            _coconut_case_a_8 = exp.left  #157 (line in Coconut source)
            _coconut_case_b_6 = exp.right  #157 (line in Coconut source)
            return _first(_coconut_case_a_8) | _first(_coconut_case_b_6)  #157 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #158 (line in Coconut source)
            _coconut_case_a_9 = exp.left  #158 (line in Coconut source)
            _coconut_case_b_7 = exp.right  #158 (line in Coconut source)
            return _first(_coconut_case_a_9) | _first(_coconut_case_b_7) if _has_epsilon(_coconut_case_a_9) else _first(_coconut_case_a_9)  #158 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #159 (line in Coconut source)
            _coconut_case_a_10 = exp.inner  #159 (line in Coconut source)
            return _first(_coconut_case_a_10)  #159 (line in Coconut source)


        raise _coconut.NotImplementedError  #152 (line in Coconut source)
else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('1 exp', {"exp": '_RegExp', "return": 'T.FrozenSet[int]'})  #152 (line in Coconut source)
    def _first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """The numbers of the symbols that a match can start with."""  #152 (line in Coconut source)
        while True:  #152 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #152 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
            if not _coconut_match_check_4:  #155 (line in Coconut source)
                if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Epsilon):  #155 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Epsilon and _coconut.len(_coconut_match_temp_35) == 0 else _coconut_match_data_fields(_coconut_match_temp_35, Epsilon, 'Epsilon', 0)  #155 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_4 = True  #155 (line in Coconut source)
                if _coconut_match_check_4:  #155 (line in Coconut source)

                    return _coconut.frozenset()  #155 (line in Coconut source)

            if not _coconut_match_check_4:  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, Symbol):  #156 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Symbol and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Symbol, 'Symbol', 2)  #156 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_38[1]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_4 = True  #156 (line in Coconut source)
                if _coconut_match_check_4:  #156 (line in Coconut source)
                    n = _coconut_match_set_name_n  #156 (line in Coconut source)

                    return _coconut.frozenset([n])  #156 (line in Coconut source)

            if not _coconut_match_check_4:  #157 (line in Coconut source)
                if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_39, Or):  #157 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Or and _coconut.len(_coconut_match_temp_39) == 2 else _coconut_match_data_fields(_coconut_match_temp_39, Or, 'Or', 2)  #157 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #157 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_40[0]  #157 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_40[1]  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_4 = True  #157 (line in Coconut source)
                if _coconut_match_check_4:  #157 (line in Coconut source)
                    a = _coconut_match_set_name_a  #157 (line in Coconut source)
                    b = _coconut_match_set_name_b  #157 (line in Coconut source)

                    return _first(a) | _first(b)  #157 (line in Coconut source)

            if not _coconut_match_check_4:  #158 (line in Coconut source)
                if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #158 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Concat):  #158 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Concat and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Concat, 'Concat', 2)  #158 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #158 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_42[0]  #158 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_42[1]  #158 (line in Coconut source)
                            if not _coconut_match_kwargs:  #158 (line in Coconut source)
                                _coconut_match_check_4 = True  #158 (line in Coconut source)
                if _coconut_match_check_4:  #158 (line in Coconut source)
                    a = _coconut_match_set_name_a  #158 (line in Coconut source)
                    b = _coconut_match_set_name_b  #158 (line in Coconut source)

                    if _has_epsilon(a):  #158 (line in Coconut source)
                        return _first(a) | _first(b)  #158 (line in Coconut source)
                    try:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = _first is _coconut_recursive_func_2  #158 (line in Coconut source)
                    except _coconut.NameError:  #158 (line in Coconut source)
                        _coconut_tre_check_0 = False  #158 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #158 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a,), {}  #158 (line in Coconut source)
                        continue  #158 (line in Coconut source)
                    else:  #158 (line in Coconut source)
                        return _coconut_tail_call_of(_first)(a)  #158 (line in Coconut source)


            if not _coconut_match_check_4:  #159 (line in Coconut source)
                if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Star):  #159 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Star and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Star, 'Star', 1)  #159 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #159 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_44[0]  #159 (line in Coconut source)
                            if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                _coconut_match_check_4 = True  #159 (line in Coconut source)
                if _coconut_match_check_4:  #159 (line in Coconut source)
                    a = _coconut_match_set_name_a  #159 (line in Coconut source)

                    try:  #159 (line in Coconut source)
                        _coconut_tre_check_0 = _first is _coconut_recursive_func_2  #159 (line in Coconut source)
                    except _coconut.NameError:  #159 (line in Coconut source)
                        _coconut_tre_check_0 = False  #159 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #159 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a,), {}  #159 (line in Coconut source)
                        continue  #159 (line in Coconut source)
                    else:  #159 (line in Coconut source)
                        return _coconut_tail_call_of(_first)(a)  #159 (line in Coconut source)




            if _coconut_match_check_4 is False:  #152 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _first', _coconut_match_args, _coconut_match_kwargs)  #152 (line in Coconut source)
            return None  #152 (line in Coconut source)

    _coconut_recursive_func_2 = _first  #152 (line in Coconut source)



if TYPE_CHECKING:  #162 (line in Coconut source)
    def _reversed(exp: _RegExp) -> _RegExp:  #162 (line in Coconut source)

        if _coconut.isinstance(exp, Or):  #164 (line in Coconut source)
            _coconut_case_a_11 = exp.left  #164 (line in Coconut source)
            _coconut_case_b_8 = exp.right  #164 (line in Coconut source)
            return Or(_reversed(_coconut_case_a_11), _reversed(_coconut_case_b_8))  #164 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #165 (line in Coconut source)
            _coconut_case_a_12 = exp.left  #165 (line in Coconut source)
            _coconut_case_b_9 = exp.right  #165 (line in Coconut source)
            return Concat(_reversed(_coconut_case_b_9), _reversed(_coconut_case_a_12))  #165 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #166 (line in Coconut source)
            _coconut_case_a_13 = exp.inner  #166 (line in Coconut source)
            return Star(_reversed(_coconut_case_a_13))  #166 (line in Coconut source)
        return exp  #167 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_match_params('0 exp', {"exp": '_RegExp', "return": '_RegExp'})  #162 (line in Coconut source)
    def _reversed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        if not _coconut_match_check_5:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Or):  #164 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Or and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, Or, 'Or', 2)  #164 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_46[0]  #164 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_46[1]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_5 = True  #164 (line in Coconut source)
            if _coconut_match_check_5:  #164 (line in Coconut source)
                a = _coconut_match_set_name_a  #164 (line in Coconut source)
                b = _coconut_match_set_name_b  #164 (line in Coconut source)

                return Or(_reversed(a), _reversed(b))  #164 (line in Coconut source)

        if not _coconut_match_check_5:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Concat):  #165 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Concat and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Concat, 'Concat', 2)  #165 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_48[0]  #165 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_48[1]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_5 = True  #165 (line in Coconut source)
            if _coconut_match_check_5:  #165 (line in Coconut source)
                a = _coconut_match_set_name_a  #165 (line in Coconut source)
                b = _coconut_match_set_name_b  #165 (line in Coconut source)

                return Concat(_reversed(b), _reversed(a))  #165 (line in Coconut source)

        if not _coconut_match_check_5:  #166 (line in Coconut source)
            if _coconut_match_args_len == 1:  #166 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #166 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Star):  #166 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Star and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Star, 'Star', 1)  #166 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #166 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_50[0]  #166 (line in Coconut source)
                        if not _coconut_match_kwargs:  #166 (line in Coconut source)
                            _coconut_match_check_5 = True  #166 (line in Coconut source)
            if _coconut_match_check_5:  #166 (line in Coconut source)
                a = _coconut_match_set_name_a  #166 (line in Coconut source)

                return Star(_reversed(a))  #166 (line in Coconut source)

        if not _coconut_match_check_5:  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("exp" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exp")  #167 (line in Coconut source)
                _coconut_match_set_name_exp = _coconut_match_temp_51  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_5 = True  #167 (line in Coconut source)
            if _coconut_match_check_5:  #167 (line in Coconut source)
                exp = _coconut_match_set_name_exp  #167 (line in Coconut source)

                return exp  #167 (line in Coconut source)



        if _coconut_match_check_5 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reversed', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    def _follow(exp: _RegExp, n: int) -> T.FrozenSet[int]:  #170 (line in Coconut source)
        """The numbers of those that can come after a symbol."""  #170 (line in Coconut source)

        if _coconut.isinstance(exp, Or):  #173 (line in Coconut source)
            _coconut_case_a_14 = exp.left  #173 (line in Coconut source)
            _coconut_case_b_10 = exp.right  #173 (line in Coconut source)
            return _follow(_coconut_case_a_14, n) | _follow(_coconut_case_b_10, n)  #173 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #174 (line in Coconut source)
            _coconut_case_a_15 = exp.left  #175 (line in Coconut source)
            _coconut_case_b_11 = exp.right  #175 (line in Coconut source)
            return (_follow(_coconut_case_a_15, n)  #175 (line in Coconut source)
                | _follow(_coconut_case_b_11, n)  #176 (line in Coconut source)
                | (_first(_coconut_case_b_11) if n in _first(_reversed(_coconut_case_a_15)) else _coconut.frozenset()))  #177 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #179 (line in Coconut source)
            _coconut_case_a_16 = exp.inner  #179 (line in Coconut source)
            return _follow(_coconut_case_a_16, n) | (_first(_coconut_case_a_16) if n in _first(_reversed(_coconut_case_a_16)) else _coconut.frozenset())  #179 (line in Coconut source)
        return _coconut.frozenset()  #180 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_match_params('1 exp, n', {"exp": '_RegExp', "n": 'int', "return": 'T.FrozenSet[int]'})  #170 (line in Coconut source)
    def _follow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """The numbers of those that can come after a symbol."""  #170 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_6:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Or):  #173 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Or and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, Or, 'Or', 2)  #173 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_53  #173 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_54[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_54[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_6 = True  #173 (line in Coconut source)
            if _coconut_match_check_6:  #173 (line in Coconut source)
                a = _coconut_match_set_name_a  #173 (line in Coconut source)
                b = _coconut_match_set_name_b  #173 (line in Coconut source)
                n = _coconut_match_set_name_n  #173 (line in Coconut source)

                return _follow(a, n) | _follow(b, n)  #173 (line in Coconut source)

        if not _coconut_match_check_6:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #174 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Concat):  #174 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Concat and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, Concat, 'Concat', 2)  #174 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_56  #174 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_57[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_57[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_6 = True  #174 (line in Coconut source)
            if _coconut_match_check_6:  #174 (line in Coconut source)
                a = _coconut_match_set_name_a  #174 (line in Coconut source)
                b = _coconut_match_set_name_b  #174 (line in Coconut source)
                n = _coconut_match_set_name_n  #174 (line in Coconut source)

                return (_follow(a, n)  #175 (line in Coconut source)
                    | _follow(b, n)  #176 (line in Coconut source)
                    | (_first(b) if n in _first(_reversed(a)) else _coconut.frozenset()))  #177 (line in Coconut source)

        if not _coconut_match_check_6:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #179 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, Star):  #179 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Star and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, Star, 'Star', 1)  #179 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_59  #179 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_60[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_6 = True  #179 (line in Coconut source)
            if _coconut_match_check_6:  #179 (line in Coconut source)
                a = _coconut_match_set_name_a  #179 (line in Coconut source)
                n = _coconut_match_set_name_n  #179 (line in Coconut source)

                return _follow(a, n) | (_first(a) if n in _first(_reversed(a)) else _coconut.frozenset())  #179 (line in Coconut source)

        if not _coconut_match_check_6:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
            if _coconut_match_args_len == 2:  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_6 = True  #180 (line in Coconut source)
            if _coconut_match_check_6:  #180 (line in Coconut source)

                return _coconut.frozenset()  #180 (line in Coconut source)



        if _coconut_match_check_6 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _follow', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _has_finite_path(exp: _RegExp) -> bool:  #183 (line in Coconut source)

        if _coconut.isinstance(exp, Or):  #185 (line in Coconut source)
            a = exp.left  #185 (line in Coconut source)
            _coconut_case_b_12 = exp.right  #185 (line in Coconut source)
            return _has_finite_path(a) or _has_finite_path(_coconut_case_b_12)  #185 (line in Coconut source)
        if _coconut.isinstance(exp, Concat):  #186 (line in Coconut source)
            _coconut_case_b_13 = exp.right  #186 (line in Coconut source)
            return _has_finite_path(_coconut_case_b_13)  #186 (line in Coconut source)
        if _coconut.isinstance(exp, Star):  #187 (line in Coconut source)
            return False  #187 (line in Coconut source)
        return True  #188 (line in Coconut source)


else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('1 exp', {"exp": '_RegExp', "return": 'bool'})  #183 (line in Coconut source)
    def _has_finite_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)

        while True:  #183 (line in Coconut source)
            _coconut_match_check_7 = False  # type: _coconut.bool  #183 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
            if not _coconut_match_check_7:  #185 (line in Coconut source)
                if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Or):  #185 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Or and _coconut.len(_coconut_match_temp_61) == 2 else _coconut_match_data_fields(_coconut_match_temp_61, Or, 'Or', 2)  #185 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #185 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_62[0]  #185 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[1]  #185 (line in Coconut source)
                            if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                _coconut_match_check_7 = True  #185 (line in Coconut source)
                if _coconut_match_check_7:  #185 (line in Coconut source)
                    a = _coconut_match_set_name_a  #185 (line in Coconut source)
                    b = _coconut_match_set_name_b  #185 (line in Coconut source)

                    if TYPE_CHECKING:  #185 (line in Coconut source)
                        return _has_finite_path(a) or _has_finite_path(b)  #185 (line in Coconut source)
                    else:  #185 (line in Coconut source)
                        _coconut_tail_operand_1 = _has_finite_path(a)  #185 (line in Coconut source)
                        if _coconut_tail_operand_1:  #185 (line in Coconut source)
                            return _coconut_tail_operand_1  #185 (line in Coconut source)
                        try:  #185 (line in Coconut source)
                            _coconut_tre_check_0 = _has_finite_path is _coconut_recursive_func_3  #185 (line in Coconut source)
                        except _coconut.NameError:  #185 (line in Coconut source)
                            _coconut_tre_check_0 = False  #185 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #185 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #185 (line in Coconut source)
                            continue  #185 (line in Coconut source)
                        else:  #185 (line in Coconut source)
                            return _coconut_tail_call_of(_has_finite_path)(b)  #185 (line in Coconut source)


            if not _coconut_match_check_7:  #186 (line in Coconut source)
                if _coconut_match_args_len == 1:  #186 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Concat):  #186 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Concat and _coconut.len(_coconut_match_temp_63) == 2 else _coconut_match_data_fields(_coconut_match_temp_63, Concat, 'Concat', 2)  #186 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_64[1]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_7 = True  #186 (line in Coconut source)
                if _coconut_match_check_7:  #186 (line in Coconut source)
                    b = _coconut_match_set_name_b  #186 (line in Coconut source)

                    try:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = _has_finite_path is _coconut_recursive_func_3  #186 (line in Coconut source)
                    except _coconut.NameError:  #186 (line in Coconut source)
                        _coconut_tre_check_0 = False  #186 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #186 (line in Coconut source)
                        continue  #186 (line in Coconut source)
                    else:  #186 (line in Coconut source)
                        return _coconut_tail_call_of(_has_finite_path)(b)  #186 (line in Coconut source)


            if not _coconut_match_check_7:  #187 (line in Coconut source)
                if _coconut_match_args_len == 1:  #187 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, Star):  #187 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Star and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Star, 'Star', 1)  #187 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_7 = True  #187 (line in Coconut source)
                if _coconut_match_check_7:  #187 (line in Coconut source)

                    return False  #187 (line in Coconut source)

            if not _coconut_match_check_7:  #188 (line in Coconut source)
                if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_7 = True  #188 (line in Coconut source)
                if _coconut_match_check_7:  #188 (line in Coconut source)

                    return True  #188 (line in Coconut source)



            if _coconut_match_check_7 is False:  #183 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _has_finite_path', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)
            return None  #183 (line in Coconut source)

    _coconut_recursive_func_3 = _has_finite_path  #183 (line in Coconut source)



@_coconut_tco  #191 (line in Coconut source)
def _read(symbol: Parsec[T.Any], text: str) -> _RegExp:  #191 (line in Coconut source)
    _coconut_case_match_to_0 = parse(_regexp(symbol).__bind__(lambda exp: (_as)(eof, exp)), text, text)  #192 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #193 (line in Coconut source)
        _coconut_match_set_name_problem = _coconut.unmatched  #193 (line in Coconut source)
        problem = _coconut.unmatched  #193 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #193 (line in Coconut source)
        _coconut_match_temp_67 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut_match_temp_67 is not None:  #193 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_67[0]  #193 (line in Coconut source)
            _coconut_case_match_check_0 = True  #193 (line in Coconut source)
    if _coconut_case_match_check_0:  #193 (line in Coconut source)
        problem = _coconut_match_set_name_problem  #193 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #193 (line in Coconut source)
        return _coconut_tail_call_of(badUsage)(f"parsing regular exp: {problem}")  #194 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #195 (line in Coconut source)
            _coconut_match_set_name_exp = _coconut.unmatched  #195 (line in Coconut source)
            exp = _coconut.unmatched  #195 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #195 (line in Coconut source)
            _coconut_match_temp_68 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
            if _coconut_match_temp_68 is not None:  #195 (line in Coconut source)
                _coconut_match_set_name_exp = _coconut_match_temp_68[0]  #195 (line in Coconut source)
                _coconut_case_match_check_0 = True  #195 (line in Coconut source)
        if _coconut_case_match_check_0:  #195 (line in Coconut source)
            exp = _coconut_match_set_name_exp  #195 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #195 (line in Coconut source)
            if _has_finite_path(exp):  #196 (line in Coconut source)
                badUsage(  #197 (line in Coconut source)
                    "The regular expression contains a finite path which is something that will "  #198 (line in Coconut source)
                    + "fail to match since we do not have a distinct end-of-input symbol on "  #199 (line in Coconut source)
                    + "infinite streams.")  #200 (line in Coconut source)
            if _has_epsilon(exp):  #202 (line in Coconut source)
                badUsage(  #203 (line in Coconut source)
                    "The regular expression matches a language that contains epsilon. This cannot "  #204 (line in Coconut source)
                    + "be handled on infinite streams, since we do not have a distinct "  #205 (line in Coconut source)
                    + "end-of-input symbol.")  #206 (line in Coconut source)
            return _numbered(exp, 0)[0]  #208 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #192 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #192 (line in Coconut source)
                _coconut.match_already_handled()  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #192 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #191 (line in Coconut source)


def _automaton(  #211 (line in Coconut source)
    exp: _RegExp,  #212 (line in Coconut source)
    matches: _coconut.typing.Callable[[T.Any], Stream[bool]],  #213 (line in Coconut source)
    reset: Stream[bool]  #214 (line in Coconut source)
    ) -> Stream[bool]:  #215 (line in Coconut source)
    """A stream for each symbol, of whether it has just been matched."""  #216 (line in Coconut source)
    symbols = _symbols(exp)  #217 (line in Coconut source)
    first = _first(exp)  #218 (line in Coconut source)
    backwards = _reversed(exp)  #219 (line in Coconut source)
    start: Stream[bool] = (_coconut_op_U2b_U2b)([True,], false)  #220 (line in Coconut source)

    @_coconut_tco  #222 (line in Coconut source)
    def matched(symbol: Symbol) -> Stream[bool]:  #222 (line in Coconut source)
        if symbol.value is _ANY:  #223 (line in Coconut source)
            return true  #223 (line in Coconut source)
        return _coconut_tail_call_of(matches)(symbol.value)  #223 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(matched, None, lambda: {"Symbol": lambda: Symbol, "Stream": lambda: Stream, "bool": lambda: bool})  #222 (line in Coconut source)


    def reached(symbol: Symbol) -> Stream[bool]:  #225 (line in Coconut source)
        return reduce((_coconut_op_U7c_U7c), [  #225 (line in Coconut source)
            *([start,] if symbol.number in first else []),  #226 (line in Coconut source)
            *(streams[i] for i in sorted(_follow(backwards, symbol.number)))],  #227 (line in Coconut source)
            false)  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(reached, None, lambda: {"Symbol": lambda: Symbol, "Stream": lambda: Stream, "bool": lambda: bool})  #225 (line in Coconut source)


    @_coconut_tco  #230 (line in Coconut source)
    def delayed(symbol: Symbol) -> Stream[bool]:  #230 (line in Coconut source)
        return _coconut_tail_call_of(mux)(  #230 (line in Coconut source)
            reset, (_coconut_op_U2b_U2b)([False,], ((_coconut_op_U26_U26)(  #231 (line in Coconut source)
            matched(symbol), (symbol.number in first)))), (_coconut_op_U2b_U2b)([False,], (lambda: (_coconut_op_U26_U26)(  #232 (line in Coconut source)
            matched(symbol), reached(symbol)))))  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(delayed, None, lambda: {"Symbol": lambda: Symbol, "Stream": lambda: Stream, "bool": lambda: bool})  #230 (line in Coconut source)


    streams: T.List[Stream[bool]] = list(map(delayed, symbols))  #236 (line in Coconut source)
    return reduce((_coconut_op_U7c_U7c), streams, start)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_automaton)  #211 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def copilotRegexp(  #240 (line in Coconut source)
    stream: Stream[T.Any],  #241 (line in Coconut source)
    text: str,  #242 (line in Coconut source)
    reset: Stream[bool]  #243 (line in Coconut source)
    ) -> Stream[bool]:  #244 (line in Coconut source)
    """
    copilotRegexp :: (Typed t, SymbolParser t, Eq t)
                  => Stream t -> SourceName -> Stream Bool -> Stream Bool
    -- whether what the stream had until the step before this one is matched, since the last
    --  time that reset was true
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_automaton)(  #251 (line in Coconut source)
        _read(  #252 (line in Coconut source)
            _true_or_false() if stream.streamType is bool else _quoted(_numeral()), text),  #253 (line in Coconut source)
        (lambda value: stream if value is True else stream == value),  #255 (line in Coconut source)
        reset)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copilotRegexp)  #240 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def copilotRegexpB(  #260 (line in Coconut source)
    text: str,  #261 (line in Coconut source)
    named: _coconut.typing.Union[T.Mapping[str, Stream[bool]], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Stream[bool]])]],  #262 (line in Coconut source)
    reset: Stream[bool]  #263 (line in Coconut source)
    ) -> Stream[bool]:  #264 (line in Coconut source)
    """
    copilotRegexpB :: SourceName -> [(StreamName, Stream Bool)] -> Stream Bool -> Stream Bool
    -- the same, where the symbols are streams of bools, which can be true at the same time
    """  #268 (line in Coconut source)
    streams = dict(named)  #269 (line in Coconut source)
    return _coconut_tail_call_of(_automaton)(  #270 (line in Coconut source)
        _read(_quoted(_name()), text),  #271 (line in Coconut source)
        (lambda name: streams[name] if name in streams else badUsage(  #272 (line in Coconut source)
            f"boolean stream {name} is not defined")),  #273 (line in Coconut source)
        reset)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copilotRegexpB)  #260 (line in Coconut source)


__all__ = [  #279 (line in Coconut source)
    "Concat",  #280 (line in Coconut source)
    "copilotRegexp",  #281 (line in Coconut source)
    "copilotRegexpB",  #282 (line in Coconut source)
    "Epsilon",  #283 (line in Coconut source)
    "Or",  #284 (line in Coconut source)
    "Star",  #285 (line in Coconut source)
    "Symbol"]  #286 (line in Coconut source)
