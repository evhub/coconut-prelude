#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8b35712f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Happy/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Happy: makes parsers from grammars, as Haskell's Happy does. They read
each token once, and never go back (LALR(1)), and a grammar that doesn't say
which of two things something is gets found out when the parser is made:

    calc = happy({
        "int": TokenInt,
        "var": TokenVar,
        **{c: Sym(c) for c in "+-*/()="},
    }, {
        "Exp": [
            ("'let' var '=' Exp 'in' Exp", Let),
            ("Exp '+' Exp", Plus),
            ("Exp '-' Exp", Minus),
            ("Exp '*' Exp", Times),
            ("'-' Exp %prec NEG", Negate),
            ("'(' Exp ')'", ident),
            ("int", Int),
            ("var", Var),
        ],
    }, precedence=[nonassoc("in"), left("+", "-"), left("*"), left("NEG")])

    calc(tokens)

The first argument says what the tokens are. Each name has either a type,
whose instances are that token, a value that the token is equal to, or a
function that gives something for a token, or None if it isn't one of these.
A token that isn't there is equal to its name, as 'let' is here.

The second has the rules, with what each can be, and a function of its parts.
What's in quotes isn't given to the function, and other tokens are what's in
their field, if their type has just one, or else themselves. ("" is nothing at
all.) The first rule is what's parsed, or else start says which.

A rule can have parameters, that can be anything that a rule can be made of:

    "sepBy(p, sep)": [("p", x => [x]), ("sepBy(p, sep) sep p", (xs, _, x) => [*xs, x])],
    "Args": [("'(' sepBy(Exp, ',') ')'", ident)],

precedence has operators, those that bind the least first, and says what's
between two of them belongs to. %prec gives a rule the precedence of something
else, and %shift one that's lower than any, so that it goes on as long as it
can. If it still isn't clear what some tokens are, it's an error, unless
expect is how many times that is, and then a parser goes on instead of ending
a rule. calc.info() is a description of everything that the parser does.

Errors are given to a function, whose result is that of the whole parser:

    happy(..., onError=(rest, expected) => Left(...))

with the tokens from the wrong one on, and the names of those that could have
been there. The word error in a rule is for what's missing before some token
that can't come yet. The word catch is for a part that's wrong, after which
the parser goes on: then report=(rest, expected, go_on) => ... is called for
each error, and go_on() is the result of the rest.

An action can be one of a monad's, as monadic(func), and the parser then is
one too. With lexer=(action, eof), such as (alexMonadScan, EOF()), the tokens
come from that action, until the one that's eof, and calc.action() runs it.

A grammar with many tokens is faster with kinds, a function from a token to its
name and its value, for which the first argument is only a list of the names.

Text.Happy.GLR makes parsers of grammars with more than one answer.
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



if TYPE_CHECKING:  #67 (line in Coconut source)
    import typing as T  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    try:  #67 (line in Coconut source)
        T = _coconut.typing  #67 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #67 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #67 (line in Coconut source)

from prelude.base.classes import bind  #69 (line in Coconut source)
from prelude.base.classes import pure  #69 (line in Coconut source)
from prelude.base.types import error  #70 (line in Coconut source)
from prelude.Text.Happy.Grammar import CATCH  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import EOF  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import ERROR  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import Precedence  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import left  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import nonassoc  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import right  #71 (line in Coconut source)
from prelude.Text.Happy.Grammar import toGrammar  #71 (line in Coconut source)
from prelude.Text.Happy.Tables import Accept  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import Cell  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import MustFail  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import Reduce  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import Shift  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import Tables  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import checked  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import genTables  #74 (line in Coconut source)
from prelude.Text.Happy.Tables import info  #74 (line in Coconut source)
from prelude.util import field_names  #77 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'T.Mapping[str, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Callable[..., T.Any]]))]]')  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'T.Mapping[str, _coconut.typing.Sequence[((_coconut.typing.Tuple[str, _coconut.typing.Callable[..., T.Any]]))]]', _coconut.globals())  #80 (line in Coconut source)



# Actions in monads:


class _Monadic(_coconut.NamedTuple("_Monadic", [("func", '_coconut.typing.Callable[..., T.Any]'), ("looks", 'bool'), ("again", 'bool')])):  #86 (line in Coconut source)
    """An action whose result is an action of a monad."""  #87 (line in Coconut source)


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('func', 'looks', 'again')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        func: _coconut.typing.Callable[..., T.Any]  #86 (line in Coconut source)
        looks: bool  #86 (line in Coconut source)
        again: bool  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, looks, again,) = _coconut.data_field_getters(3)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'looks', 'again'))  #86 (line in Coconut source)

def monadic(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #90 (line in Coconut source)
    """
    {% func }
    -- for a rule whose value is the result of an action
    """  #94 (line in Coconut source)
    return _Monadic(func, False, False)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadic)  #90 (line in Coconut source)


def monadicToken(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #98 (line in Coconut source)
    """
    {%^ func }
    -- the same, but it's also given the next token, before the other parts
    """  #102 (line in Coconut source)
    return _Monadic(func, True, False)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicToken)  #98 (line in Coconut source)


def monadicAgain(func: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #106 (line in Coconut source)
    """
    {%% func }
    -- the same, and then the next token is read again, which the action
    --  has to have put back into the lexer
    """  #111 (line in Coconut source)
    return _Monadic(func, True, True)  #112 (line in Coconut source)


# Tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monadicAgain)  #106 (line in Coconut source)


class _Spec(_coconut.NamedTuple("_Spec", [("kind", 'str'), ("test", 'T.Any')])):  #118 (line in Coconut source)
    """How a token is told from others: a function to its value, or None."""  #119 (line in Coconut source)


    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('kind', 'test')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        kind: str  #118 (line in Coconut source)
        test: T.Any  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, test,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'test'))  #118 (line in Coconut source)

if TYPE_CHECKING:  #122 (line in Coconut source)
    def _test(spec: T.Any) -> (_coconut.typing.Callable[[T.Any], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any,])]]):  #122 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.is_instance(spec, _coconut_case_instance_0):  #125 (line in Coconut source)
            _coconut_case_spec_0 = spec  #125 (line in Coconut source)
            return ((lambda t: (t[0],) if (isinstance)(t, _coconut_case_spec_0) else None) if _has_one_field(_coconut_case_spec_0) else  #125 (line in Coconut source)
                (lambda t: (t,) if (isinstance)(t, _coconut_case_spec_0) else None))  #126 (line in Coconut source)
        _coconut_case_spec_1 = spec  #128 (line in Coconut source)
        if callable(_coconut_case_spec_1):  #128 (line in Coconut source)
            return (lambda t: (found,) if (found := _coconut_case_spec_1(t)) is not None else None)  #129 (line in Coconut source)
        return lambda t: (t,) if t == spec else None  #131 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'T.Any', "return": '(_coconut.typing.Callable[[T.Any], _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any,])]])'})  #122 (line in Coconut source)
    def _test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #122 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #122 (line in Coconut source)
        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #124 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, type):  #124 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_0  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #124 (line in Coconut source)

                return ((lambda t: (t[0],) if (isinstance)(t, spec) else None) if _has_one_field(spec)  #125 (line in Coconut source)
                    else (lambda t: (t,) if (isinstance)(t, spec) else None))  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #128 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_1  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #128 (line in Coconut source)
                if callable(spec):  #128 (line in Coconut source)

                    return (lambda t: (found,) if (found := spec(t)) is not None else None)  #129 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_0 = False  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #131 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_2  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #131 (line in Coconut source)

                return lambda t: (t,) if t == spec else None  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #122 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _test', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)




def _has_one_field(tp: type) -> bool:  #134 (line in Coconut source)
    return (_coconut.issubclass(tp, tuple) and len(field_names(tp)) == 1)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_one_field)  #134 (line in Coconut source)


def _specs(kinds: _coconut.typing.Sequence[str], tokens: T.Mapping[str, T.Any]) -> T.List[_Spec]:  #139 (line in Coconut source)
    _coconut_where_named_0 = {  #141 (line in Coconut source)
        name if name[0] == "'" and len(name) > 2 else f"'{name}'": t  #142 (line in Coconut source)
        for name, t in tokens.items()}  #143 (line in Coconut source)


    # Parsers:


    return [_Spec(kind, _test(_coconut_where_named_0.get(kind, kind[1:-1]))) for kind in kinds]  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_specs)  #139 (line in Coconut source)


class _Rule(_coconut.NamedTuple("_Rule", [("name", 'str'), ("size", 'int'), ("given", '_coconut.typing.Sequence[int]'), ("action", 'T.Any')])):  #150 (line in Coconut source)
    """What to do when all of a rule has been read."""  #151 (line in Coconut source)


    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('name', 'size', 'given', 'action')  #150 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        name: str  #150 (line in Coconut source)
        size: int  #150 (line in Coconut source)
        given: _coconut.typing.Sequence[int]  #150 (line in Coconut source)
        action: T.Any  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, size, given, action,) = _coconut.data_field_getters(4)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'size', 'given', 'action'))  #150 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)
if TYPE_CHECKING:  #154 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.typing.Tuple['Tables', '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]', '_coconut.typing.Sequence[T.Mapping[str, int]]', '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]', '_coconut.typing.Sequence[_Rule]', '_coconut.typing.Sequence[_Spec]', 'int', 'T.Any', 'T.Any', 'T.Any', '_coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #154 (line in Coconut source)
        __match_args__ = ('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer', 'kinds')  #154 (line in Coconut source)
        def __new__(cls,  #154 (line in Coconut source)
            tables: 'Tables',  #155 (line in Coconut source)
            rows: '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]',  #156 (line in Coconut source)
            gotos: '_coconut.typing.Sequence[T.Mapping[str, int]]',  #157 (line in Coconut source)
            defaults: '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]',  #158 (line in Coconut source)
            rules: '_coconut.typing.Sequence[_Rule]',  #159 (line in Coconut source)
            specs: '_coconut.typing.Sequence[_Spec]',  #160 (line in Coconut source)
            start: 'int',  #161 (line in Coconut source)
            onError: 'T.Any',  #162 (line in Coconut source)
            report: 'T.Any',  #163 (line in Coconut source)
            lexer: 'T.Any',  #164 (line in Coconut source)
            kinds: '_coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]') -> 'Parser[_coconut.typing.Any]':  #165 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def tables(self) -> 'Tables':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def rows(self) -> '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def gotos(self) -> '_coconut.typing.Sequence[T.Mapping[str, int]]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def defaults(self) -> '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def rules(self) -> '_coconut.typing.Sequence[_Rule]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def specs(self) -> '_coconut.typing.Sequence[_Spec]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def start(self) -> 'int':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def onError(self) -> 'T.Any':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def report(self) -> 'T.Any':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def lexer(self) -> 'T.Any':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
        @_coconut.property  #154 (line in Coconut source)
        def kinds(self) -> '_coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]':  #154 (line in Coconut source)
            raise _coconut.NotImplementedError()  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    class _coconut_data_fields_Parser(_coconut.NamedTuple("Parser", [("tables", 'Tables'), ("rows", '_coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]'), ("gotos", '_coconut.typing.Sequence[T.Mapping[str, int]]'), ("defaults", '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]'), ("rules", '_coconut.typing.Sequence[_Rule]'), ("specs", '_coconut.typing.Sequence[_Spec]'), ("start", 'int'), ("onError", 'T.Any'), ("report", 'T.Any'), ("lexer", 'T.Any'), ("kinds", '_coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #154 (line in Coconut source)
        __slots__ = ()  #154 (line in Coconut source)
class Parser(_coconut_data_fields_Parser[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #154 (line in Coconut source)
    """
    A parser of lists of tokens, for calling: its rows say what each state
    does for a token, as the number of the next state, or -1 - rule.
    """  #170 (line in Coconut source)

    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer', 'kinds')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        tables: Tables  #154 (line in Coconut source)
        rows: _coconut.typing.Sequence[T.Mapping[str, _coconut.typing.Optional[int]]]  #154 (line in Coconut source)
        gotos: _coconut.typing.Sequence[T.Mapping[str, int]]  #154 (line in Coconut source)
        defaults: _coconut.typing.Sequence[(_coconut.typing.Optional[int])]  #154 (line in Coconut source)
        rules: _coconut.typing.Sequence[_Rule]  #154 (line in Coconut source)
        specs: _coconut.typing.Sequence[_Spec]  #154 (line in Coconut source)
        start: int  #154 (line in Coconut source)
        onError: T.Any  #154 (line in Coconut source)
        report: T.Any  #154 (line in Coconut source)
        lexer: T.Any  #154 (line in Coconut source)
        kinds: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tables, rows, gotos, defaults, rules, specs, start, onError, report, lexer, kinds,) = _coconut.data_field_getters(11)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

    @_coconut_tco  #172 (line in Coconut source)
    def __call__(self, tokens: _coconut.typing.Iterable[T.Any]) -> _coconut_typevar_A_0:  #172 (line in Coconut source)
        """
        calc :: [Token] -> A
        """  #175 (line in Coconut source)
        return _coconut_tail_call_of(_finished)(  #176 (line in Coconut source)
            self,  #177 (line in Coconut source)
            _begun(self, tokens if (_coconut.isinstance)(tokens, (list, tuple)) else [*tokens,]))  #178 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def action(self) -> T.Any:  #181 (line in Coconut source)
        """
        %lexer
        -- the action that parses what its lexer gives
        """  #185 (line in Coconut source)
        return _coconut_tail_call_of(_finished)(self, _begun(self, None))  #186 (line in Coconut source)


    @_coconut_tco  #188 (line in Coconut source)
    def starting(self, name: str) -> Parser[T.Any]:  #188 (line in Coconut source)
        """
        %name calc name
        -- the parser for another of its starts
        """  #192 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(start=self.tables.starting(name))  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def info(self) -> str:  #195 (line in Coconut source)
        """
        happy --info
        -- the grammar, its conflicts, and what each state does
        """  #199 (line in Coconut source)
        return _coconut_tail_call_of(info)(self.tables)  #200 (line in Coconut source)


    def __repr__(self) -> str:  #202 (line in Coconut source)
        return (f"<Parser with {len(self.rules)} rules and {len(self.rows)} states>")  #203 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tables', 'rows', 'gotos', 'defaults', 'rules', 'specs', 'start', 'onError', 'report', 'lexer', 'kinds'))  #202 (line in Coconut source)

def happy(  #207 (line in Coconut source)
    tokens: _coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Sequence[str]],  #208 (line in Coconut source)
    rules: Rules,  #209 (line in Coconut source)
    start: _coconut.typing.Union[str, _coconut.typing.Sequence[str]]=(),  #210 (line in Coconut source)
    precedence: _coconut.typing.Sequence[Precedence]=(),  #211 (line in Coconut source)
    expect: int=0,  #212 (line in Coconut source)
    partial: _coconut.typing.Union[bool, _coconut.typing.Sequence[str]]=False,  #213 (line in Coconut source)
    onError: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[str]], T.Any])]=None,  #214 (line in Coconut source)
    report: _coconut.typing.Optional[(_coconut.typing.Callable[[_coconut.typing.Sequence[T.Any], _coconut.typing.Sequence[str], _coconut.typing.Callable[[], T.Any]], T.Any])]=None,  #215 (line in Coconut source)
    lexer: _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]=None,  #216 (line in Coconut source)
    kinds: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[str, T.Any])])]=None  #217 (line in Coconut source)
    ) -> Parser[T.Any]:  #218 (line in Coconut source)
    """
    -- a parser. start can be the names of a few rules, for starting to choose
    --  from, and a partial one ends where there isn't any more that fits,
    --  rather than at the end. Which of the starts are partial can be a list
    """  #223 (line in Coconut source)
    _coconut_where_grammar_0 = toGrammar(  #237 (line in Coconut source)
        tokens,  #238 (line in Coconut source)
        rules,  #239 (line in Coconut source)
        [start,] if (_coconut.isinstance)(start, str) else start,  #240 (line in Coconut source)
        precedence,  #241 (line in Coconut source)
        partial)  #242 (line in Coconut source)
    _coconut_where_tables_0 = checked(genTables(_coconut_where_grammar_0), expect)  #244 (line in Coconut source)


    return Parser(  #224 (line in Coconut source)
        _coconut_where_tables_0,  #225 (line in Coconut source)
        [{t: _encoded(c) for t, c in row.items()} for row in _coconut_where_tables_0.actions],  #226 (line in Coconut source)
        [state.gotos for state in _coconut_where_tables_0.states],  #227 (line in Coconut source)
        [None if r is None else -1 - r for r in _coconut_where_tables_0.defaults],  #228 (line in Coconut source)
        [_Rule(p.name, len(p.symbols), p.given, p.action) for p in _coconut_where_grammar_0.productions],  #229 (line in Coconut source)
        _specs(_coconut_where_grammar_0.tokens, tokens) if (isinstance)(tokens, T.Mapping) else [],  #230 (line in Coconut source)
        0,  #231 (line in Coconut source)
        (happyError if onError is None else onError),  #232 (line in Coconut source)
        report,  #233 (line in Coconut source)
        lexer if lexer is None else (lexer[0], _test(lexer[1])),  #234 (line in Coconut source)
        kinds)  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(happy)  #207 (line in Coconut source)


if TYPE_CHECKING:  #247 (line in Coconut source)
    def _encoded(c: Cell) -> _coconut.typing.Optional[int]:  #247 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #247 (line in Coconut source)
            if _coconut.isinstance(c, _coconut.unhandled_data_type(Cell, 3)[0] or Cell):  #247 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Shift, 1)[0] or Shift) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Reduce, 1)[0] or Reduce) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Accept, 0)[0] or Accept) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(MustFail, 0)[0] or MustFail):  #247 (line in Coconut source)
                    pass  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #247 (line in Coconut source)
            else:  #247 (line in Coconut source)
                _coconut.match_must_be_total(c)  #247 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Shift, 'Shift', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Reduce, 'Reduce', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Accept, 'Accept', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, MustFail, 'MustFail', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #249 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #249 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Shift)  #249 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Shift)(_coconut_case_item_0))[0]  #249 (line in Coconut source)
            return n  #249 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #250 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #250 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Reduce)  #250 (line in Coconut source)
            r = _coconut.data_fields_tuple(_coconut.fields_of(Reduce)(_coconut_case_item_1))[0]  #250 (line in Coconut source)
            return -1 - r  #250 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Accept, _coconut.typing.cast(Accept, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #251 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #251 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #251 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #251 (line in Coconut source)
            return -1  #251 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(MustFail, _coconut.typing.cast(MustFail, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #252 (line in Coconut source)
        if _coconut.isinstance(c, Cell) and _coconut.bool():  #252 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Cell)(c))[0]  #252 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #252 (line in Coconut source)
            return None  #252 (line in Coconut source)


        raise _coconut.NotImplementedError  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    @_coconut_match_params('1 c', {"c": 'Cell', "return": '_coconut.typing.Optional[int]'})  #247 (line in Coconut source)
    def _encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #247 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #247 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #247 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #247 (line in Coconut source)
        if not TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_sentinel  #247 (line in Coconut source)
        if not _coconut_match_check_1:  #249 (line in Coconut source)
            if not TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))) if _coconut_match_args_len == 1 else False  #249 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #249 (line in Coconut source)
                if _coconut_match_args_len == 1:  #249 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #249 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #249 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_4, Cell, 'Cell', 3)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #249 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_3[0]  #249 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_5, Shift if TYPE_CHECKING or _coconut_type(Shift) is _coconut_type else _coconut_checkable(Shift)):  #249 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Shift, 'Shift', 1)  # type: _coconut_matched_fields  #249 (line in Coconut source)
                                if _coconut_match_temp_6 is not None:  #249 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_6[0]  #249 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #249 (line in Coconut source)
                                        _coconut_match_check_1 = True  #249 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #249 (line in Coconut source)
                                    _coconut_match_check_1 = None  #249 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_5, Shift, 'Shift', 1, ())  #249 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #249 (line in Coconut source)
                            _coconut_match_check_1 = None  #249 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Cell, 'Cell', 3, ())  #249 (line in Coconut source)
                if _coconut_match_check_1:  #249 (line in Coconut source)
                    n = _coconut_match_set_name_n  #249 (line in Coconut source)

                    return n  #249 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #250 (line in Coconut source)
                if _coconut_match_args_len == 1:  #250 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #250 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #250 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #250 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #250 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8[0]  #250 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_9, Reduce if TYPE_CHECKING or _coconut_type(Reduce) is _coconut_type else _coconut_checkable(Reduce)):  #250 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Reduce, 'Reduce', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #250 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_10[0]  #250 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                                        _coconut_match_check_1 = True  #250 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #250 (line in Coconut source)
                                    _coconut_match_check_1 = None  #250 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Reduce, 'Reduce', 1, ())  #250 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #250 (line in Coconut source)
                            _coconut_match_check_1 = None  #250 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Cell, 'Cell', 3, ())  #250 (line in Coconut source)
                if _coconut_match_check_1:  #250 (line in Coconut source)
                    r = _coconut_match_set_name_r  #250 (line in Coconut source)

                    return -1 - r  #250 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #251 (line in Coconut source)
                if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #251 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #251 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #251 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #251 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #251 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_13, Accept if TYPE_CHECKING or _coconut_type(Accept) is _coconut_type else _coconut_checkable(Accept)):  #251 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Accept, 'Accept', 0)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #251 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                                        _coconut_match_check_1 = True  #251 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #251 (line in Coconut source)
                                    _coconut_match_check_1 = None  #251 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Accept, 'Accept', 0, ())  #251 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #251 (line in Coconut source)
                            _coconut_match_check_1 = None  #251 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Cell, 'Cell', 3, ())  #251 (line in Coconut source)
                if _coconut_match_check_1:  #251 (line in Coconut source)

                    return -1  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #252 (line in Coconut source)
                if _coconut_match_args_len == 1:  #252 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #252 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, Cell if TYPE_CHECKING or _coconut_type(Cell) is _coconut_type else _coconut_checkable(Cell))):  #252 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Cell, 'Cell', 3) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #252 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #252 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[0]  #252 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_17, MustFail if TYPE_CHECKING or _coconut_type(MustFail) is _coconut_type else _coconut_checkable(MustFail)):  #252 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, MustFail, 'MustFail', 0)  # type: _coconut_matched_fields  #252 (line in Coconut source)
                                if _coconut_match_temp_18 is not None:  #252 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                        _coconut_match_check_1 = True  #252 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #252 (line in Coconut source)
                                    _coconut_match_check_1 = None  #252 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_17, MustFail, 'MustFail', 0, ())  #252 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #252 (line in Coconut source)
                            _coconut_match_check_1 = None  #252 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Cell, 'Cell', 3, ())  #252 (line in Coconut source)
                if _coconut_match_check_1:  #252 (line in Coconut source)

                    return None  #252 (line in Coconut source)



        if not _coconut_match_check_1:  #247 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _encoded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #247 (line in Coconut source)




@_coconut_tco  #255 (line in Coconut source)
def happyError(rest: _coconut.typing.Sequence[T.Any], expected: _coconut.typing.Sequence[str]) -> T.Any:  #255 (line in Coconut source)
    """
    happyError :: [Token] -> a
    -- what onError is, unless it's given
    """  #259 (line in Coconut source)
    _coconut_where_wanted_0 = f", instead of {' or '.join(expected)}" if expected else ""  #265 (line in Coconut source)


    # Running:


    #: A state, the value that it was reached with, and what's below.
    return _coconut_tail_call_of(error)(  #260 (line in Coconut source)
        f"parse error at {rest[0]!r}" +  #261 (line in Coconut source)
        _coconut_where_wanted_0 if rest  #262 (line in Coconut source)
        else "parse error at the end" + _coconut_where_wanted_0)  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(happyError)  #255 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    _Stack = _coconut.TypeAliasType("_Stack", 'T.Any')  # type: _coconut.typing.TypeAlias  #272 (line in Coconut source)
else:  #272 (line in Coconut source)
    _Stack = _coconut_type_alias('_Stack', 'T.Any', _coconut.globals())  #272 (line in Coconut source)



class _coconut_union__Result(_coconut.union_base):  #275 (line in Coconut source)
    """What running comes to: a value, or an action, and what comes after it."""  #276 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    if TYPE_CHECKING:  #275 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Done], _coconut.typing.Type[_Wait]], ...]]'  #275 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Result]]'  #275 (line in Coconut source)
    else:  #275 (line in Coconut source)
        _coconut_union_variants = ('_Done', '_Wait')  #275 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Result = _coconut.class_named(_coconut_py_str('_Result'))(_coconut_union__Result)  #275 (line in Coconut source)
class _Done(_coconut_union__Result, _coconut.NamedTuple("_Done", [("value", 'T.Any')]), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('value',)  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        value: T.Any  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #277 (line in Coconut source)
class _Wait(_coconut_union__Result, _coconut.NamedTuple("_Wait", [("action", 'T.Any'), ("next", 'T.Any')]), _coconut.union_variant):  #278 (line in Coconut source)
    __slots__ = ()  #278 (line in Coconut source)
    _coconut_is_data = True  #278 (line in Coconut source)
    __match_args__ = ('action', 'next')  #278 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #278 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #278 (line in Coconut source)
    def __eq__(self, other):  #278 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #278 (line in Coconut source)
    def __hash__(self):  #278 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #278 (line in Coconut source)
    if not TYPE_CHECKING:  #278 (line in Coconut source)
        action: T.Any  #278 (line in Coconut source)
        next: T.Any  #278 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #278 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #278 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #278 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #278 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #278 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, next,) = _coconut.data_field_getters(2)  #278 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'next'))  #278 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    _Result: _coconut.typing.TypeAlias = _Done | _Wait  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    _coconut_union__Result.__union_variants__ = (_Done, _Wait)  #275 (line in Coconut source)
    _coconut_union__Result.__union__ = _coconut_union__Result  #275 (line in Coconut source)
    _Result = _coconut_union__Result  #275 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def _begun(p: Parser[T.Any], tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]) -> _Result:  #281 (line in Coconut source)
    return _coconut_tail_call_of(_next)(p, (p.start, None, None), tokens, 0)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begun)  #281 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _finished(p: Parser[T.Any], r: _Result) -> T.Any:  #285 (line in Coconut source)
    _coconut_case_match_to_0 = r  #286 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #287 (line in Coconut source)
    if TYPE_CHECKING:  #287 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #287 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #287 (line in Coconut source)
        x = _coconut.unmatched  #287 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, _Done):  #287 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Done and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, _Done, '_Done', 1)  #287 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #287 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_19[0]  #287 (line in Coconut source)
            _coconut_case_match_check_0 = True  #287 (line in Coconut source)
    if _coconut_case_match_check_0:  #287 (line in Coconut source)
        x = _coconut_match_set_name_x  #287 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #287 (line in Coconut source)
        if p.lexer is not None:  #287 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #287 (line in Coconut source)
        return x  #287 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #288 (line in Coconut source)
        if TYPE_CHECKING:  #288 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #288 (line in Coconut source)
            _coconut_match_set_name_action = _coconut.unmatched  #288 (line in Coconut source)
            _coconut_match_set_name_go_on = _coconut.unmatched  #288 (line in Coconut source)
            action = _coconut.unmatched  #288 (line in Coconut source)
            go_on = _coconut.unmatched  #288 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Wait):  #288 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Wait and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Wait, '_Wait', 2)  #288 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #288 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_20[0]  #288 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_temp_20[1]  #288 (line in Coconut source)
                _coconut_case_match_check_0 = True  #288 (line in Coconut source)
        if _coconut_case_match_check_0:  #288 (line in Coconut source)
            action = _coconut_match_set_name_action  #288 (line in Coconut source)
            go_on = _coconut_match_set_name_go_on  #288 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #288 (line in Coconut source)
            return _coconut_tail_call_of((bind))(action, (lambda x: _monadically(p, go_on(x))))  #288 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #286 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Done) or _coconut.isinstance(_coconut_case_match_to_0, _Wait):  #286 (line in Coconut source)
                _coconut.match_already_handled()  #286 (line in Coconut source)
            else:  #286 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #286 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #286 (line in Coconut source)

    raise _coconut_MatchError('match r:', _coconut_case_match_to_0)  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #285 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _monadically(p: Parser[T.Any], r: _Result) -> T.Any:  #291 (line in Coconut source)
    """The same, when the result has to be an action."""  #292 (line in Coconut source)
    _coconut_case_match_to_1 = r  #293 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #294 (line in Coconut source)
    if TYPE_CHECKING:  #294 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #294 (line in Coconut source)
        x = _coconut.unmatched  #294 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, _Done):  #294 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Done and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Done, '_Done', 1)  #294 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #294 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #294 (line in Coconut source)
            _coconut_case_match_check_1 = True  #294 (line in Coconut source)
    if _coconut_case_match_check_1:  #294 (line in Coconut source)
        x = _coconut_match_set_name_x  #294 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #294 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #294 (line in Coconut source)
    if TYPE_CHECKING:  #295 (line in Coconut source)
        assert not _coconut.isinstance(r, _Done)  #295 (line in Coconut source)
    return _coconut_tail_call_of(_finished)(p, r)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_monadically)  #291 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _next(p: Parser[T.Any], stack: _Stack, tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]], at: int) -> _Result:  #298 (line in Coconut source)
    """
    happyNewToken
    """  #301 (line in Coconut source)
    if tokens is None:  #302 (line in Coconut source)
        return _Wait(p.lexer[0], (lambda t: _with_token(p, stack, None, at, t, p.lexer[1](t) is not None)))  #302 (line in Coconut source)
    if at < len(tokens):  #303 (line in Coconut source)
        return _coconut_tail_call_of(_with_token)(p, stack, tokens, at, tokens[at], False)  #303 (line in Coconut source)
    return _coconut_tail_call_of(_go)(p, stack, tokens, at, None, EOF, None, stack)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #298 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def _with_token(  #308 (line in Coconut source)
    p: Parser[T.Any],  #309 (line in Coconut source)
    stack: _Stack,  #310 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #311 (line in Coconut source)
    at: int,  #312 (line in Coconut source)
    token: T.Any,  #313 (line in Coconut source)
    end: bool  #314 (line in Coconut source)
    ) -> _Result:  #315 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where_value_0 = (EOF, token) if end else _kind_of(p, token)  #317 (line in Coconut source)


    return _coconut_tail_call_of(_go)(p, stack, tokens, at, token, _coconut_where_kind_0, _coconut_where_value_0, stack)  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_token)  #308 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _kind_of(p: Parser[T.Any], token: T.Any) -> (_coconut.typing.Tuple[str, T.Any]):  #320 (line in Coconut source)
    """What a token is called, and its value."""  #321 (line in Coconut source)
    if p.kinds is not None:  #322 (line in Coconut source)
        return _coconut_tail_call_of(_quoted_kind)(*p.kinds(token))  #322 (line in Coconut source)
    return next((  #322 (line in Coconut source)
            (s.kind, found[0])  #324 (line in Coconut source)
            for s in p.specs  #325 (line in Coconut source)
            for found in [s.test(token),]  #326 (line in Coconut source)
            if found is not None),  #327 (line in Coconut source)
        ("", token))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind_of)  #320 (line in Coconut source)


def _quoted_kind(kind: str, value: T.Any) -> (_coconut.typing.Tuple[str, T.Any]):  #333 (line in Coconut source)
    return (f"'{kind}'", value)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted_kind)  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _go(  #336 (line in Coconut source)
    p: Parser[T.Any],  #337 (line in Coconut source)
    stack: _Stack,  #338 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #339 (line in Coconut source)
    at: int,  #340 (line in Coconut source)
    token: T.Any,  #341 (line in Coconut source)
    kind: str,  #342 (line in Coconut source)
    value: T.Any,  #343 (line in Coconut source)
    before: _Stack  #344 (line in Coconut source)
    ) -> _Result:  #345 (line in Coconut source)
    """
    happyDoAction
    -- before is the stack from when the token was read, from which to see what
    --  could have been there instead of it
    """  #350 (line in Coconut source)
    state = stack[0]  #351 (line in Coconut source)
    act = p.rows[state].get(kind, p.defaults[state])  #352 (line in Coconut source)
    if act is None:  #353 (line in Coconut source)
        return _coconut_tail_call_of(_failed)(p, stack, tokens, at, token, kind, value, before)  #354 (line in Coconut source)
    if act >= 0:  #355 (line in Coconut source)
        return _coconut_tail_call_of(_next)(p, (act, value, stack), tokens, at + 1)  #356 (line in Coconut source)
    if act == -1:  #357 (line in Coconut source)
        return _Done(stack[1])  #358 (line in Coconut source)
    rule = p.rules[-1 - act]  #359 (line in Coconut source)
    below, values = _popped(stack, rule.size, ())  #360 (line in Coconut source)
    given = [values[i] for i in rule.given]  #361 (line in Coconut source)
    to = p.gotos[below[0]][rule.name]  #362 (line in Coconut source)
    if (_coconut.isinstance)(rule.action, _Monadic):  #363 (line in Coconut source)
        func, looks, again = rule.action  #364 (line in Coconut source)
        return _Wait(  #365 (line in Coconut source)
            func(token, *given) if looks else func(*given), (  #366 (line in Coconut source)
                (lambda x: _next(p, (to, x, below), tokens, at)) if again  #368 (line in Coconut source)
                else (  #369 (line in Coconut source)
                    lambda x: _go(p, (to, x, below), tokens, at, token, kind, value, before))))  #370 (line in Coconut source)
    return _coconut_tail_call_of(_go)(  #374 (line in Coconut source)
        p, (to, rule.action(*given), below), tokens, at, token, kind, value, before)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go)  #336 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def _popped(stack: _Stack, n: int, done: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[_Stack, _coconut.typing.Sequence[T.Any]]):  #379 (line in Coconut source)
    while True:  #379 (line in Coconut source)
        if n == 0:  #380 (line in Coconut source)
            return (stack, done)  #380 (line in Coconut source)
        try:  #380 (line in Coconut source)
            _coconut_tre_check_0 = _popped is _coconut_recursive_func_0  #380 (line in Coconut source)
        except _coconut.NameError:  #380 (line in Coconut source)
            _coconut_tre_check_0 = False  #380 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #380 (line in Coconut source)
            (stack, n, done,) = (stack[2], n - 1, (stack[1], *done),)  #380 (line in Coconut source)
            continue  #380 (line in Coconut source)
        else:  #380 (line in Coconut source)
            return _coconut_tail_call_of(_popped)(stack[2], n - 1, (stack[1], *done))  #380 (line in Coconut source)
        return None  #379 (line in Coconut source)





_coconut_recursive_func_0 = _popped  #379 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popped)  #379 (line in Coconut source)


# Errors:
@_coconut_tco  #386 (line in Coconut source)
def _failed(  #386 (line in Coconut source)
    p: Parser[T.Any],  #387 (line in Coconut source)
    stack: _Stack,  #388 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #389 (line in Coconut source)
    at: int,  #390 (line in Coconut source)
    token: T.Any,  #391 (line in Coconut source)
    kind: str,  #392 (line in Coconut source)
    value: T.Any,  #393 (line in Coconut source)
    before: _Stack  #394 (line in Coconut source)
    ) -> _Result:  #395 (line in Coconut source)
    """
    happyFail
    -- looks for a rule that says error, or else says what's wrong, and looks
    --  for one that says catch
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(_fixing)(  #401 (line in Coconut source)
        p, stack, _coconut_complex_partial(_after_fixing, {1: p, 2: stack, 3: tokens, 4: at, 5: token, 6: kind, 7: value, 8: before}, 9, ()))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #386 (line in Coconut source)


if TYPE_CHECKING:  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    def _after_fixing(fixed: _Fixed, p: Parser[T.Any], stack: _Stack, tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]], at: int, token: T.Any, kind: str, value: T.Any, before: _Stack) -> _Result:  #406 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #406 (line in Coconut source)
            if _coconut.isinstance(fixed, _coconut.unhandled_data_type(_Accepted, 1)[0] or _Accepted) or _coconut.isinstance(fixed, _coconut.unhandled_data_type(_Shifted, 1)[0] or _Shifted) or _coconut.isinstance(fixed, _coconut.unhandled_data_type(_Stuck, 0)[0] or _Stuck):  #406 (line in Coconut source)
                pass  #406 (line in Coconut source)
            else:  #406 (line in Coconut source)
                _coconut.match_must_be_total(fixed)  #406 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, _Accepted, '_Accepted', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _Shifted, '_Shifted', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _Stuck, '_Stuck', 0)  # type: _coconut_matched_fields  #421 (line in Coconut source)
        if _coconut.isinstance(fixed, _Accepted):  #418 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(_Accepted)(fixed))[0]  #418 (line in Coconut source)
            return _Done(x)  #418 (line in Coconut source)
        if _coconut.isinstance(fixed, _Shifted):  #419 (line in Coconut source)
            to = _coconut.data_fields_tuple(_coconut.fields_of(_Shifted)(fixed))[0]  #419 (line in Coconut source)
            return _go(p, to, tokens, at, token, kind, value, to)  #420 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_Stuck, _coconut.typing.cast(_Stuck, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #421 (line in Coconut source)
        if _coconut.is_instance(fixed, _coconut_case_instance_3):  #421 (line in Coconut source)
            _coconut_where_rest_0 = (  #429 (line in Coconut source)
                tokens[at:] if tokens is not None  #430 (line in Coconut source)
                else [] if kind == EOF  #431 (line in Coconut source)
                else [token,])  #432 (line in Coconut source)
            _coconut_where_expected_0 = [  #434 (line in Coconut source)
                t[1:-1] for t in p.tables.grammar.tokens if _would_shift(p, before, t)]  #435 (line in Coconut source)


            return _ended(p, (  #421 (line in Coconut source)
                p.onError(_coconut_where_rest_0, _coconut_where_expected_0) if p.report is None  #422 (line in Coconut source)
                else p.report(  #423 (line in Coconut source)
                    _coconut_where_rest_0, _coconut_where_expected_0, lambda: _finished(p, _resumed(p, stack, tokens, at, token, kind, value)))))  #426 (line in Coconut source)

        raise _coconut.NotImplementedError  #406 (line in Coconut source)
else:  #406 (line in Coconut source)
    @_coconut_tco  #406 (line in Coconut source)
    @_coconut_match_params('1 fixed, p, stack, tokens, at, token, kind, value, before', {"fixed": '_Fixed', "p": 'Parser[T.Any]', "stack": '_Stack', "tokens": '_coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]', "at": 'int', "token": 'T.Any', "kind": 'str', "value": 'T.Any', "before": '_Stack', "return": '_Result'})  #406 (line in Coconut source)
    def _after_fixing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #406 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #406 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #406 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #406 (line in Coconut source)
        if not _coconut_match_check_2:  #418 (line in Coconut source)
            if _coconut_match_args_len == 9:  #418 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #418 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Accepted):  #418 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, _Accepted, '_Accepted', 1)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #418 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #418 (line in Coconut source)
                        if not _coconut_match_kwargs:  #418 (line in Coconut source)
                            _coconut_match_check_2 = True  #418 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #418 (line in Coconut source)
                        _coconut_match_check_2 = None  #418 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, _Accepted, '_Accepted', 1, ())  #418 (line in Coconut source)
            if _coconut_match_check_2:  #418 (line in Coconut source)
                x = _coconut_match_set_name_x  #418 (line in Coconut source)

                return _Done(x)  #418 (line in Coconut source)

        if not _coconut_match_check_2:  #419 (line in Coconut source)
            if _coconut_match_args_len == 9 and not _coconut_match_kwargs or (_coconut_match_args_len == 9) and ("p" not in _coconut_match_kwargs) and ("tokens" not in _coconut_match_kwargs) and ("at" not in _coconut_match_kwargs) and ("token" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs) and ("value" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #419 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[1]  #419 (line in Coconut source)
                _coconut_match_set_name_tokens = _coconut_match_args[3]  #419 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[4]  #419 (line in Coconut source)
                _coconut_match_set_name_token = _coconut_match_args[5]  #419 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_args[6]  #419 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[7]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, _Shifted):  #419 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, _Shifted, '_Shifted', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #419 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_25[0]  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_2 = True  #419 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #419 (line in Coconut source)
                        _coconut_match_check_2 = None  #419 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, _Shifted, '_Shifted', 1, ())  #419 (line in Coconut source)
            if _coconut_match_check_2:  #419 (line in Coconut source)
                to = _coconut_match_set_name_to  #419 (line in Coconut source)
                p = _coconut_match_set_name_p  #419 (line in Coconut source)
                tokens = _coconut_match_set_name_tokens  #419 (line in Coconut source)
                at = _coconut_match_set_name_at  #419 (line in Coconut source)
                token = _coconut_match_set_name_token  #419 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #419 (line in Coconut source)
                value = _coconut_match_set_name_value  #419 (line in Coconut source)

                return _coconut_tail_call_of(_go)(p, to, tokens, at, token, kind, value, to)  #420 (line in Coconut source)

        if not _coconut_match_check_2:  #421 (line in Coconut source)
            if _coconut_match_args_len == 9 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 9) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stack" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tokens" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("at" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("token" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 6) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 7) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 8) != ("before" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #421 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #421 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stack")  #421 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tokens")  #421 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("at")  #421 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("token")  #421 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[6] if _coconut_match_args_len > 6 else _coconut_match_kwargs.pop("kind")  #421 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[7] if _coconut_match_args_len > 7 else _coconut_match_kwargs.pop("value")  #421 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[8] if _coconut_match_args_len > 8 else _coconut_match_kwargs.pop("before")  #421 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Stuck):  #421 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_26, _Stuck, '_Stuck', 0)  # type: _coconut_matched_fields  #421 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_27  #421 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_28  #421 (line in Coconut source)
                    _coconut_match_set_name_tokens = _coconut_match_temp_29  #421 (line in Coconut source)
                    _coconut_match_set_name_at = _coconut_match_temp_30  #421 (line in Coconut source)
                    _coconut_match_set_name_token = _coconut_match_temp_31  #421 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_32  #421 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_33  #421 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_34  #421 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #421 (line in Coconut source)
                        if not _coconut_match_kwargs:  #421 (line in Coconut source)
                            _coconut_match_check_2 = True  #421 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #421 (line in Coconut source)
                        _coconut_match_check_2 = None  #421 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_26, _Stuck, '_Stuck', 0, ())  #421 (line in Coconut source)
            if _coconut_match_check_2:  #421 (line in Coconut source)
                p = _coconut_match_set_name_p  #421 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #421 (line in Coconut source)
                tokens = _coconut_match_set_name_tokens  #421 (line in Coconut source)
                at = _coconut_match_set_name_at  #421 (line in Coconut source)
                token = _coconut_match_set_name_token  #421 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #421 (line in Coconut source)
                value = _coconut_match_set_name_value  #421 (line in Coconut source)
                before = _coconut_match_set_name_before  #421 (line in Coconut source)

                _coconut_where_rest_0 = (tokens[at:] if tokens is not None  #430 (line in Coconut source)
                    else [] if kind == EOF  #431 (line in Coconut source)
                    else [token,])  #432 (line in Coconut source)
                _coconut_where_expected_0 = [t[1:-1] for t in p.tables.grammar.tokens if _would_shift(p, before, t)]  #435 (line in Coconut source)


                return _coconut_tail_call_of(_ended)(p, (  #421 (line in Coconut source)
                    p.onError(_coconut_where_rest_0, _coconut_where_expected_0) if p.report is None  #422 (line in Coconut source)
                    else p.report(  #423 (line in Coconut source)
                        _coconut_where_rest_0, _coconut_where_expected_0, lambda: _finished(p, _resumed(p, stack, tokens, at, token, kind, value)))))  #426 (line in Coconut source)


        if not _coconut_match_check_2:  #406 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_fixing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #406 (line in Coconut source)




def _ended(p: Parser[T.Any], result: T.Any) -> _Result:  #439 (line in Coconut source)
    return (_Done(result) if p.lexer is None else _Wait(result, _Done))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #439 (line in Coconut source)


class _coconut_union__Fixed(_coconut.union_base):  #444 (line in Coconut source)
    """Whether a rule's error was there."""  #445 (line in Coconut source)
    __slots__ = ()  #444 (line in Coconut source)
    if TYPE_CHECKING:  #444 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Stuck], _coconut.typing.Type[_Accepted], _coconut.typing.Type[_Shifted]], ...]]'  #444 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Fixed]]'  #444 (line in Coconut source)
    else:  #444 (line in Coconut source)
        _coconut_union_variants = ('_Stuck', '_Accepted', '_Shifted')  #444 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Fixed = _coconut.class_named(_coconut_py_str('_Fixed'))(_coconut_union__Fixed)  #444 (line in Coconut source)
class _Stuck(_coconut_union__Fixed, _coconut.collections.namedtuple("_Stuck", ()), _coconut.union_variant):  #446 (line in Coconut source)
    __slots__ = ()  #446 (line in Coconut source)
    _coconut_is_data = True  #446 (line in Coconut source)
    __match_args__ = ()  #446 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #446 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #446 (line in Coconut source)
    def __eq__(self, other):  #446 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #446 (line in Coconut source)
    def __hash__(self):  #446 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #446 (line in Coconut source)
    if not TYPE_CHECKING:  #446 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #446 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #446 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #446 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #446 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #446 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #446 (line in Coconut source)

class _Accepted(_coconut_union__Fixed, _coconut.NamedTuple("_Accepted", [("value", 'T.Any')]), _coconut.union_variant):  #447 (line in Coconut source)
    __slots__ = ()  #447 (line in Coconut source)
    _coconut_is_data = True  #447 (line in Coconut source)
    __match_args__ = ('value',)  #447 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #447 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #447 (line in Coconut source)
    def __eq__(self, other):  #447 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #447 (line in Coconut source)
    def __hash__(self):  #447 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #447 (line in Coconut source)
    if not TYPE_CHECKING:  #447 (line in Coconut source)
        value: T.Any  #447 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #447 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #447 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #447 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #447 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #447 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #447 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #447 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #447 (line in Coconut source)
class _Shifted(_coconut_union__Fixed, _coconut.NamedTuple("_Shifted", [("stack", '_Stack')]), _coconut.union_variant):  #448 (line in Coconut source)
    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('stack',)  #448 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        stack: _Stack  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stack,) = _coconut.data_field_getters(1)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stack',))  #448 (line in Coconut source)


if TYPE_CHECKING:  #444 (line in Coconut source)
    _Fixed: _coconut.typing.TypeAlias = _Stuck | _Accepted | _Shifted  #444 (line in Coconut source)
else:  #444 (line in Coconut source)
    _coconut_union__Fixed.__union_variants__ = (_Stuck, _Accepted, _Shifted)  #444 (line in Coconut source)
    _coconut_union__Fixed.__union__ = _coconut_union__Fixed  #444 (line in Coconut source)
    _Fixed = _coconut_union__Fixed  #444 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def _fixing(p: Parser[T.Any], stack: _Stack, done: _coconut.typing.Callable[[_Fixed], _Result]) -> _Result:  #451 (line in Coconut source)
    """
    happyTryFixup
    """  #454 (line in Coconut source)
    state = stack[0]  #455 (line in Coconut source)
    act = p.rows[state].get(ERROR, p.defaults[state])  #456 (line in Coconut source)
    if act is None:  #457 (line in Coconut source)
        return _coconut_tail_call_of(done)(_Stuck())  #458 (line in Coconut source)
    if act >= 0:  #459 (line in Coconut source)
        return _coconut_tail_call_of(done)(_Shifted((act, None, stack)))  #460 (line in Coconut source)
    if act == -1:  #461 (line in Coconut source)
        return _coconut_tail_call_of(done)(_Accepted(stack[1]))  #462 (line in Coconut source)
    rule = p.rules[-1 - act]  #463 (line in Coconut source)
    below, values = _popped(stack, rule.size, ())  #464 (line in Coconut source)
    given = [values[i] for i in rule.given]  #465 (line in Coconut source)
    to = p.gotos[below[0]][rule.name]  #466 (line in Coconut source)
    if (_coconut.isinstance)(rule.action, _Monadic):  #467 (line in Coconut source)
        if rule.action.looks:  #468 (line in Coconut source)
            return _coconut_tail_call_of(done)(_Stuck())  #468 (line in Coconut source)
        return _Wait(  #468 (line in Coconut source)
            rule.action.func(*given), lambda x: _fixing(p, (to, x, below), done))  #469 (line in Coconut source)
    return _coconut_tail_call_of(_fixing)(p, (to, rule.action(*given), below), done)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixing)  #451 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _would_shift(p: Parser[T.Any], stack: _Stack, kind: str) -> bool:  #474 (line in Coconut source)
    """Could this token come next? That takes ending rules, but not their actions."""  #475 (line in Coconut source)
    while True:  #474 (line in Coconut source)
        _coconut_where_act_0 = p.rows[stack[0]].get(kind, p.defaults[stack[0]])  #481 (line in Coconut source)


        if _coconut_where_act_0 is None:  #476 (line in Coconut source)
            return False  #476 (line in Coconut source)
        if TYPE_CHECKING:  #476 (line in Coconut source)
            return _coconut_where_act_0 >= -1 or _would_shift(p, _reduced(p, stack, _coconut_where_act_0), kind)  #479 (line in Coconut source)
        else:  #479 (line in Coconut source)
            _coconut_tail_operand_0 = _coconut_where_act_0 >= -1  #479 (line in Coconut source)
            if _coconut_tail_operand_0:  #479 (line in Coconut source)
                return _coconut_tail_operand_0  #479 (line in Coconut source)
            try:  #479 (line in Coconut source)
                _coconut_tre_check_0 = _would_shift is _coconut_recursive_func_1  #479 (line in Coconut source)
            except _coconut.NameError:  #479 (line in Coconut source)
                _coconut_tre_check_0 = False  #479 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #479 (line in Coconut source)
                (p, stack, kind,) = (p, _reduced(p, stack, _coconut_where_act_0), kind,)  #479 (line in Coconut source)
                continue  #479 (line in Coconut source)
            else:  #479 (line in Coconut source)
                return _coconut_tail_call_of(_would_shift)(p, _reduced(p, stack, _coconut_where_act_0), kind)  #479 (line in Coconut source)
        return None  #474 (line in Coconut source)

_coconut_recursive_func_1 = _would_shift  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_would_shift)  #474 (line in Coconut source)


def _reduced(p: Parser[T.Any], stack: _Stack, act: int) -> _Stack:  #484 (line in Coconut source)
    """
    happySimulateReduce
    """  #487 (line in Coconut source)
    _coconut_where_rule_0 = p.rules[-1 - act]  #489 (line in Coconut source)
    _coconut_where_below_0, _coconut_where___0 = _popped(stack, _coconut_where_rule_0.size, ())  #490 (line in Coconut source)


    return (p.gotos[_coconut_where_below_0[0]][_coconut_where_rule_0.name], None, _coconut_where_below_0)  #488 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduced)  #484 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def _resumed(  #493 (line in Coconut source)
    p: Parser[T.Any],  #494 (line in Coconut source)
    stack: _Stack,  #495 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #496 (line in Coconut source)
    at: int,  #497 (line in Coconut source)
    token: T.Any,  #498 (line in Coconut source)
    kind: str,  #499 (line in Coconut source)
    value: T.Any  #500 (line in Coconut source)
    ) -> _Result:  #501 (line in Coconut source)
    """
    happyResume
    -- goes past tokens until there's one that can come after a catch in some
    --  state that it's been in, the last one first
    """  #506 (line in Coconut source)
    _coconut_where_frames_0 = [  #512 (line in Coconut source)
        (act, None, s) for s in _distinct(_stacks(stack))  #513 (line in Coconut source)
        for act in [p.rows[s[0]].get(CATCH),] if act is not None and act >= 0]  #514 (line in Coconut source)


    if not _coconut_where_frames_0:  #508 (line in Coconut source)
        return _coconut_tail_call_of(_ended)(p, p.onError([], []))  #508 (line in Coconut source)
    return _coconut_tail_call_of(_discarding)(p, _coconut_where_frames_0, tokens, at, token, kind, value)  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resumed)  #493 (line in Coconut source)


def _stacks(stack: _Stack) -> T.List[_Stack]:  #518 (line in Coconut source)
    """A stack, and all of those below."""  #519 (line in Coconut source)
    return [*takewhile((lambda s: s is not None), iterate(lambda s: None if s is None else s[2], stack)),]  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stacks)  #518 (line in Coconut source)


def _distinct(stacks: _coconut.typing.Sequence[_Stack]) -> T.List[_Stack]:  #523 (line in Coconut source)
    """The last one in each state."""  #524 (line in Coconut source)
    return [  #525 (line in Coconut source)
        s  #526 (line in Coconut source)
        for s, seen in zip(stacks, scan(lambda so_far, s: so_far | {s[0]}, stacks, _coconut.frozenset()))  #527 (line in Coconut source)
        if s[0] not in seen]  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distinct)  #523 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _discarding(  #532 (line in Coconut source)
    p: Parser[T.Any],  #533 (line in Coconut source)
    frames: _coconut.typing.Sequence[_Stack],  #534 (line in Coconut source)
    tokens: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]],  #535 (line in Coconut source)
    at: int,  #536 (line in Coconut source)
    token: T.Any,  #537 (line in Coconut source)
    kind: str,  #538 (line in Coconut source)
    value: T.Any  #539 (line in Coconut source)
    ) -> _Result:  #540 (line in Coconut source)
    found = next((s for s in frames if _would_shift(p, s, kind)), None)  #541 (line in Coconut source)
    if found is not None:  #542 (line in Coconut source)
        return _coconut_tail_call_of(_go)(p, found, tokens, at, token, kind, value, found)  #543 (line in Coconut source)
    if kind == EOF:  #544 (line in Coconut source)
        return _coconut_tail_call_of(_ended)(p, p.onError([], []))  #545 (line in Coconut source)
    if tokens is None:  #546 (line in Coconut source)
        return _Wait(p.lexer[0], lambda t: _discarding(  #547 (line in Coconut source)
            p,  #548 (line in Coconut source)
            frames,  #549 (line in Coconut source)
            None,  #550 (line in Coconut source)
            at,  #551 (line in Coconut source)
            t,  #552 (line in Coconut source)
            *((EOF, t) if p.lexer[1](t) is not None else _kind_of(p, t))))  #553 (line in Coconut source)
    if at + 1 >= len(tokens):  #555 (line in Coconut source)
        return _coconut_tail_call_of(_discarding)(p, frames, tokens, at + 1, None, EOF, None)  #556 (line in Coconut source)
    return _coconut_tail_call_of(_discarding)(  #557 (line in Coconut source)
        p, frames, tokens, at + 1, tokens[at + 1], *_kind_of(p, tokens[at + 1]))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_discarding)  #532 (line in Coconut source)


__all__ = [  #562 (line in Coconut source)
    "happy",  #563 (line in Coconut source)
    "happyError",  #564 (line in Coconut source)
    "left",  #565 (line in Coconut source)
    "monadic",  #566 (line in Coconut source)
    "monadicAgain",  #567 (line in Coconut source)
    "monadicToken",  #568 (line in Coconut source)
    "nonassoc",  #569 (line in Coconut source)
    "Parser",  #570 (line in Coconut source)
    "right",  #571 (line in Coconut source)
    "Rules"]  #572 (line in Coconut source)
