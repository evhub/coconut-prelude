#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x31c99552

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Express/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Core: expressions, as values that can be looked into, compared,
shown, and evaluated.

An Expr is a Value, with a name and a type, or an App of one to another
(Haskell's :$). Calling an Expr applies it:

    plus = value("+", (+), type (int, int) -> int)
    show(plus(val(1), var("x", int))) == "1 + x :: Integer"

Types are found in values, and a function's in its annotations; otherwise give
one, as value does here. A variable is a Value whose name starts with _, and a
hole is one named only that.

Expressions are compared by their names and types, not their values (which
might be functions): the smaller first, and then those with more variables.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.show import show  #21 (line in Coconut source)
from prelude.base.show import showParen  #21 (line in Coconut source)
from prelude.base.show import ShowS  #21 (line in Coconut source)
from prelude.base.show import showString  #21 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.Express.Utils import appliedTy  #23 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #23 (line in Coconut source)
from prelude.Data.Express.Utils import atomic  #23 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #23 (line in Coconut source)
from prelude.Data.Express.Utils import isInfix  #23 (line in Coconut source)
from prelude.Data.Express.Utils import isInfixedPrefix  #23 (line in Coconut source)
from prelude.Data.Express.Utils import isNegativeLiteral  #23 (line in Coconut source)
from prelude.Data.Express.Utils import outernmostPrec  #23 (line in Coconut source)
from prelude.Data.Express.Utils import prec  #23 (line in Coconut source)
from prelude.Data.Express.Utils import toPrefix  #23 (line in Coconut source)
from prelude.Data.Express.Utils import tyArity  #23 (line in Coconut source)
from prelude.Data.Express.Utils import typeKey  #23 (line in Coconut source)
from prelude.Data.Typeable import _matches  #37 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #37 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #37 (line in Coconut source)
from prelude.typevars import TypeForm  #38 (line in Coconut source)
from prelude.util import of  #39 (line in Coconut source)
from prelude.util import type_parts  #39 (line in Coconut source)


class Expr():  #42 (line in Coconut source)
    """
    data Expr = Value String Dynamic | Expr :$ Expr
    """  #45 (line in Coconut source)

    #: how many values it's made of
    size: int  #48 (line in Coconut source)
    #: its type, or None if it applies something to what it doesn't take
    tp: _coconut.typing.Optional[TypeRep]  #50 (line in Coconut source)
    #: what comes first, when an expression applies a function to arguments
    head: Value  #52 (line in Coconut source)
    #: how many arguments its head gets
    nargs: int  #54 (line in Coconut source)
    #: what equal expressions have in common, which also sorts those of a size
    key: T.Tuple[T.Any, ...]  #56 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def _set(self, **fields: T.Any) -> None:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self.__dict__.update)(fields)  # NOQA (setting the fields)  #59 (line in Coconut source)


    def __call__(self, *args: Expr) -> Expr:  #61 (line in Coconut source)
        return reduce(App, args, self)  #61 (line in Coconut source)


    def __hash__(self) -> int:  #63 (line in Coconut source)
        return self._hash  #63 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #65 (line in Coconut source)
        return (self is other  #66 (line in Coconut source)
            or (_coconut.isinstance)(other, Expr)  #67 (line in Coconut source)
            and self._hash == other._hash  #68 (line in Coconut source)
            and self.key == other.key)  #69 (line in Coconut source)


    def __lt__(self, other: Expr) -> bool:  #72 (line in Coconut source)
        return exprKey(self) < exprKey(other)  #72 (line in Coconut source)


    def __le__(self, other: Expr) -> bool:  #74 (line in Coconut source)
        return exprKey(self) <= exprKey(other)  #74 (line in Coconut source)


    def __gt__(self, other: Expr) -> bool:  #76 (line in Coconut source)
        return exprKey(self) > exprKey(other)  #76 (line in Coconut source)


    def __ge__(self, other: Expr) -> bool:  #78 (line in Coconut source)
        return exprKey(self) >= exprKey(other)  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #80 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, showString(str(self)))  #81 (line in Coconut source)


    def __str__(self) -> str:  #83 (line in Coconut source)
        return f"{showExpr(self)} :: {_show_type(self)}"  #83 (line in Coconut source)


    def __repr__(self) -> str:  #85 (line in Coconut source)
        return f"<{self}>"  #85 (line in Coconut source)

    # (found when they're asked for, and then kept)

    def __getattr__(self, name: str) -> T.Any:  #88 (line in Coconut source)
        if name not in _FOUND:  #89 (line in Coconut source)
            raise AttributeError(name)  #90 (line in Coconut source)
        found = _FOUND[name](self)  #91 (line in Coconut source)
        self._set(**{name: found})  #92 (line in Coconut source)
        return found  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

class Value(Expr):  #96 (line in Coconut source)
    """
    Value :: String -> Dynamic -> Expr
    -- a constant or a variable; called with arguments, run takes as many at
    --  once as the function does in Python
    """  #101 (line in Coconut source)
    __match_args__ = ("name", "tp", "value")  #102 (line in Coconut source)

    def __init__(self, name: str, tp: TypeRep, x: T.Any, arity: int=1) -> None:  #104 (line in Coconut source)
        self._set(  #105 (line in Coconut source)
            name=name,  #106 (line in Coconut source)
            tp=tp,  #107 (line in Coconut source)
            value=x,  #108 (line in Coconut source)
            arity=arity,  #109 (line in Coconut source)
            size=1,  #110 (line in Coconut source)
            head=self,  #111 (line in Coconut source)
            nargs=0,  #112 (line in Coconut source)
            isVar=name.startswith("_"),  #113 (line in Coconut source)
            key=(0, not name.startswith("_"), typeKey(tp), *_name_key(name)))  #114 (line in Coconut source)

    #: whether it's a variable, or a hole

    isVar: bool  #118 (line in Coconut source)
    name: str  #119 (line in Coconut source)
    tp: T.Any  #120 (line in Coconut source)
    value: T.Any  #121 (line in Coconut source)
    arity: int  #122 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #122 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

class App(Expr):  #125 (line in Coconut source)
    """
    (:$) :: Expr -> Expr -> Expr
    -- applies a function, whether or not it takes such an argument
    """  #129 (line in Coconut source)
    __match_args__ = ("func", "arg")  #130 (line in Coconut source)

    isVar = False  #132 (line in Coconut source)
    func: Expr  #133 (line in Coconut source)
    arg: Expr  #134 (line in Coconut source)

    def __init__(self, func: Expr, arg: Expr) -> None:  #136 (line in Coconut source)
        self._set(  #137 (line in Coconut source)
            func=func,  #138 (line in Coconut source)
            arg=arg,  #139 (line in Coconut source)
            tp=(  #140 (line in Coconut source)
                None if func.tp is None or arg.tp is None  #141 (line in Coconut source)
                else appliedTy(func.tp, arg.tp)),  #142 (line in Coconut source)
            size=func.size + arg.size,  #144 (line in Coconut source)
            head=func.head,  #145 (line in Coconut source)
            nargs=func.nargs + 1,  #146 (line in Coconut source)
            key=(1, func.key, arg.key))  #147 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #137 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #137 (line in Coconut source)

def _name_key(name: str) -> (_coconut.typing.Tuple[int, str]):  #151 (line in Coconut source)
    """Shorter names first, but False before True."""  #152 (line in Coconut source)
    return (4 if name == "False" else len(name), name)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_key)  #151 (line in Coconut source)


if TYPE_CHECKING:  #156 (line in Coconut source)
    def _vars_of(e: Expr) -> _coconut.typing.Sequence[Expr]:  #156 (line in Coconut source)
        """An expression's different variables, sorted."""  #156 (line in Coconut source)

        if _coconut.isinstance(e, App):  #159 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #159 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #159 (line in Coconut source)
            return (func.nubVars if not arg.nubVars or func.nubVars == arg.nubVars  #160 (line in Coconut source)
                else arg.nubVars if not func.nubVars  #161 (line in Coconut source)
                else tuple(sorted({*func.nubVars, *arg.nubVars}, key=((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key")))))  #162 (line in Coconut source)
        return (e,) if e.isVar else ()  #164 (line in Coconut source)


#: what's found about an expression when it's first asked for
else:  #156 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #156 (line in Coconut source)
    def _vars_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #156 (line in Coconut source)
        """An expression's different variables, sorted."""  #156 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #156 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #156 (line in Coconut source)
        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, App):  #159 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, App, 'App', 2, data=False)  #159 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1[0]  #159 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_1[1]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                func = _coconut_match_set_name_func  #159 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #159 (line in Coconut source)

                return (func.nubVars if not arg.nubVars or func.nubVars == arg.nubVars  #160 (line in Coconut source)
                    else arg.nubVars if not func.nubVars  #161 (line in Coconut source)
                    else tuple(sorted({*func.nubVars, *arg.nubVars}, key=((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key")))))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #164 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_2  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_0 = True  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                e = _coconut_match_set_name_e  #164 (line in Coconut source)

                return (e,) if e.isVar else ()  #164 (line in Coconut source)




        if _coconut_match_check_0 is False:  #156 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _vars_of', _coconut_match_args, _coconut_match_kwargs)  #156 (line in Coconut source)




_FOUND: T.Mapping[str, _coconut.typing.Callable[[Expr], T.Any]] = {  #168 (line in Coconut source)
    "_hash": lambda e: hash(e.key),  #169 (line in Coconut source)
    "nubVars": _vars_of,  #170 (line in Coconut source)
    "sortKey": lambda e: (  #171 (line in Coconut source)
        e.size,  #172 (line in Coconut source)
        -len(e.nubVars),  #173 (line in Coconut source)
        -len(vars(e)),  #174 (line in Coconut source)
        len(nubConsts(e)),  #175 (line in Coconut source)
        e.key)}  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


def exprKey(e: Expr) -> T.Any:  #181 (line in Coconut source)
    """What compare goes by: how complex an expression is, and then its names."""  #182 (line in Coconut source)
    return e.sortKey  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exprKey)  #181 (line in Coconut source)


def complexityKey(e: Expr) -> T.Tuple[int, ...]:  #186 (line in Coconut source)
    """What compareComplexity goes by."""  #187 (line in Coconut source)
    return exprKey(e)[:-1]  #188 (line in Coconut source)


# Making them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(complexityKey)  #186 (line in Coconut source)


def value(name: str, x: T.Any, tp: T.Any=None) -> Expr:  #194 (line in Coconut source)
    """
    value :: Typeable a => String -> a -> Expr
    -- a name for a value, and its type if it can't be found in it: a function
    --  of type (int, int) -> int takes two arguments at once, as usual in
    --  Python, and expressions can apply it to one at a time all the same
    """  #200 (line in Coconut source)
    return Value(name, typeOf(x) if tp is None else asTypeRep(tp), x, _python_arity(tp, x))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #194 (line in Coconut source)


def _python_arity(tp: T.Any, x: T.Any) -> int:  #204 (line in Coconut source)
    _coconut_where___0, _coconut_where_args_0 = ((), ()) if tp is None or (isinstance)(tp, TypeRep) else type_parts(tp)  #209 (line in Coconut source)


    return (len(_coconut_where_args_0[0]) if _coconut_where_args_0 and (_coconut.isinstance)(_coconut_where_args_0[0], list)  #205 (line in Coconut source)
        else max(tyArity(typeOf(x)), 1) if tp is None and callable(x)  #206 (line in Coconut source)
        else 1)  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_arity)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def val(x: T.Any, tp: T.Any=None) -> Expr:  #212 (line in Coconut source)
    """
    val :: (Typeable a, Show a) => a -> Expr
    -- a value that's named as it's shown
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(value)(show(x), x, tp)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(val)  #212 (line in Coconut source)


def var(name: str, tp: T.Any) -> Expr:  #220 (line in Coconut source)
    """
    var :: Typeable a => String -> a -> Expr
    -- a variable of a type
    """  #224 (line in Coconut source)
    return Value("_" + name, asTypeRep(tp), undefinedVar)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(var)  #220 (line in Coconut source)


class _Undefined():  #228 (line in Coconut source)
    """What a variable's value is."""  #229 (line in Coconut source)

    def __repr__(self) -> str:  #231 (line in Coconut source)
        return "undefined"  #231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #231 (line in Coconut source)

undefinedVar: T.Any = _Undefined()  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def applied(func: Expr, arg: Expr) -> Maybe[Expr]:  #237 (line in Coconut source)
    """
    ($$) :: Expr -> Expr -> Maybe Expr
    -- applies a function, if it takes such an argument
    """  #241 (line in Coconut source)
    _coconut_where_e_0 = App(func, arg)  #243 (line in Coconut source)


    # Evaluating:


    if _coconut_where_e_0.tp is None:  #242 (line in Coconut source)
        return nothing  #242 (line in Coconut source)
    return _coconut_tail_call_of(Just)(_coconut_where_e_0)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applied)  #237 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #249 (line in Coconut source)

def evaluate(e: Expr, tp: TypeForm[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #249 (line in Coconut source)
    """
    evaluate :: Typeable a => Expr -> Maybe a
    -- what an expression gives, if that's of this type
    """  #253 (line in Coconut source)
    return (  #254 (line in Coconut source)
        nothing if e.tp is None or not (_matches)(e.tp, asTypeRep(tp))  #255 (line in Coconut source)
        else T.cast(Maybe[_coconut_typevar_A_0], Just(evl(e))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #249 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def eval(otherwise: _coconut_typevar_A_1, e: Expr) -> _coconut_typevar_A_1:  #260 (line in Coconut source)
    """
    eval :: Typeable a => a -> Expr -> a
    -- what an expression gives, or this if it doesn't have the same type
    """  #264 (line in Coconut source)
    if e.tp is not None and (_matches)(e.tp, typeOf(otherwise)):  #266 (line in Coconut source)
        return _coconut_tail_call_of(evl)(e)  #266 (line in Coconut source)
    return otherwise  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #260 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def evl(e: Expr) -> T.Any:  #271 (line in Coconut source)
    """
    evl :: Typeable a => Expr -> a
    -- what an expression gives (an error for one with variables)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(applyAll)(_value_of(e.head), e.head.arity, [evl(x) for x in unfoldApp(e)[1:]])  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evl)  #271 (line in Coconut source)


if TYPE_CHECKING:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    def _value_of(e: Value) -> T.Any:  #279 (line in Coconut source)

        if e.isVar:  #281 (line in Coconut source)
            return error(  #281 (line in Coconut source)
                f"Data.Express: cannot evaluate the variable {showExpr(e)}")  #282 (line in Coconut source)
        return e.value  #284 (line in Coconut source)


else:  #279 (line in Coconut source)
    @_coconut_tco  #279 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Value', "return": 'T.Any'})  #279 (line in Coconut source)
    def _value_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #279 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #279 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #279 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #279 (line in Coconut source)
        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #281 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_3  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                e = _coconut_match_set_name_e  #281 (line in Coconut source)
                if e.isVar:  #281 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #281 (line in Coconut source)
                        f"Data.Express: cannot evaluate the variable {showExpr(e)}")  #282 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_1 = False  #281 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #284 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_4  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                e = _coconut_match_set_name_e  #284 (line in Coconut source)

                return e.value  #284 (line in Coconut source)



        if _coconut_match_check_1 is False:  #279 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_of', _coconut_match_args, _coconut_match_kwargs)  #279 (line in Coconut source)




if TYPE_CHECKING:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    def applyAll(func: T.Any, arity: int, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #287 (line in Coconut source)
        """
    Applies a function that takes this many arguments at once to a list of
    them, which can be shorter, or longer if it gives another function.
    """  #287 (line in Coconut source)

        _coconut_case_func_0 = func  #293 (line in Coconut source)
        if not args:  #293 (line in Coconut source)
            return _coconut_case_func_0  #293 (line in Coconut source)
        _coconut_case_func_1 = func  #294 (line in Coconut source)
        if len(args) == arity:  #294 (line in Coconut source)
            return _coconut_case_func_1(*args)  #294 (line in Coconut source)
        _coconut_case_func_2 = func  #295 (line in Coconut source)
        if len(args) < arity:  #295 (line in Coconut source)
            return lambda *more: applyAll(_coconut_case_func_2, arity, [*args, *more])  #296 (line in Coconut source)
        return of(func(*args[:arity]), *args[arity:])  #297 (line in Coconut source)


# Questions:


else:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    @_coconut_match_params('0 func, arity, args', {"func": 'T.Any', "arity": 'int', "args": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #287 (line in Coconut source)
    def applyAll(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        """
    Applies a function that takes this many arguments at once to a list of
    them, which can be shorter, or longer if it gives another function.
    """  #287 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #287 (line in Coconut source)
        if not _coconut_match_check_2:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("func" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #293 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_5  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_2 = True  #293 (line in Coconut source)
            if _coconut_match_check_2:  #293 (line in Coconut source)
                func = _coconut_match_set_name_func  #293 (line in Coconut source)
                args = _coconut_match_set_name_args  #293 (line in Coconut source)
                if not args:  #293 (line in Coconut source)

                    return func  #293 (line in Coconut source)
                else:  #293 (line in Coconut source)
                    _coconut_match_check_2 = False  #293 (line in Coconut source)

        if not _coconut_match_check_2:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arity" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #294 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arity")  #294 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #294 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #294 (line in Coconut source)
                _coconut_match_set_name_arity = _coconut_match_temp_7  #294 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_8  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_2 = True  #294 (line in Coconut source)
            if _coconut_match_check_2:  #294 (line in Coconut source)
                func = _coconut_match_set_name_func  #294 (line in Coconut source)
                arity = _coconut_match_set_name_arity  #294 (line in Coconut source)
                args = _coconut_match_set_name_args  #294 (line in Coconut source)
                if len(args) == arity:  #294 (line in Coconut source)

                    return _coconut_tail_call_of(func)(*args)  #294 (line in Coconut source)
                else:  #294 (line in Coconut source)
                    _coconut_match_check_2 = False  #294 (line in Coconut source)

        if not _coconut_match_check_2:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arity" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #295 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arity")  #295 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #295 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #295 (line in Coconut source)
                _coconut_match_set_name_arity = _coconut_match_temp_10  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_11  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_2 = True  #295 (line in Coconut source)
            if _coconut_match_check_2:  #295 (line in Coconut source)
                func = _coconut_match_set_name_func  #295 (line in Coconut source)
                arity = _coconut_match_set_name_arity  #295 (line in Coconut source)
                args = _coconut_match_set_name_args  #295 (line in Coconut source)
                if len(args) < arity:  #295 (line in Coconut source)

                    return lambda *more: applyAll(func, arity, [*args, *more])  #296 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_2 = False  #295 (line in Coconut source)

        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("arity" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #297 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("arity")  #297 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #297 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #297 (line in Coconut source)
                _coconut_match_set_name_arity = _coconut_match_temp_13  #297 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_14  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                func = _coconut_match_set_name_func  #297 (line in Coconut source)
                arity = _coconut_match_set_name_arity  #297 (line in Coconut source)
                args = _coconut_match_set_name_args  #297 (line in Coconut source)

                return _coconut_tail_call_of(of)(func(*args[:arity]), *args[arity:])  #297 (line in Coconut source)






        if _coconut_match_check_2 is False:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyAll', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)




@_coconut_tco  #303 (line in Coconut source)
def typ(e: Expr) -> TypeRep:  #303 (line in Coconut source)
    """
    typ :: Expr -> TypeRep
    -- (an error if it's ill-typed)
    """  #307 (line in Coconut source)
    if e.tp is not None:  #308 (line in Coconut source)
        return e.tp  #308 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #308 (line in Coconut source)
        f"Data.Express.typ: type mismatch, {_show_type(e)}")  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typ)  #303 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def mtyp(e: Expr) -> Maybe[TypeRep]:  #313 (line in Coconut source)
    """
    mtyp :: Expr -> Maybe TypeRep
    """  #316 (line in Coconut source)
    if e.tp is None:  #317 (line in Coconut source)
        return nothing  #317 (line in Coconut source)
    return _coconut_tail_call_of(Just)(e.tp)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mtyp)  #313 (line in Coconut source)


def isIllTyped(e: Expr) -> bool:  #320 (line in Coconut source)
    return e.tp is None  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIllTyped)  #320 (line in Coconut source)


def isWellTyped(e: Expr) -> bool:  #323 (line in Coconut source)
    return e.tp is not None  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isWellTyped)  #323 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def isFun(e: Expr) -> bool:  #326 (line in Coconut source)
    return _coconut_tail_call_of(isFunTy)(typ(e))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFun)  #326 (line in Coconut source)


def isVar(e: Expr) -> bool:  #329 (line in Coconut source)
    """
    isVar :: Expr -> Bool
    """  #332 (line in Coconut source)
    return e.isVar  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isVar)  #329 (line in Coconut source)


def isConst(e: Expr) -> bool:  #336 (line in Coconut source)
    """
    isConst :: Expr -> Bool
    """  #339 (line in Coconut source)
    return (_coconut.isinstance)(e, Value) and not e.isVar  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isConst)  #336 (line in Coconut source)


def isValue(e: Expr) -> bool:  #343 (line in Coconut source)
    """
    isValue :: Expr -> Bool
    -- whether it's a constant or a variable
    """  #347 (line in Coconut source)
    return (_coconut.isinstance)(e, Value)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValue)  #343 (line in Coconut source)


def isApp(e: Expr) -> bool:  #351 (line in Coconut source)
    return (_coconut.isinstance)(e, App)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isApp)  #351 (line in Coconut source)


def hasVar(e: Expr) -> bool:  #354 (line in Coconut source)
    """
    hasVar :: Expr -> Bool
    """  #357 (line in Coconut source)
    return bool(e.nubVars)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVar)  #354 (line in Coconut source)


def isGround(e: Expr) -> bool:  #361 (line in Coconut source)
    return not e.nubVars  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isGround)  #361 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def arity(e: Expr) -> int:  #364 (line in Coconut source)
    """
    arity :: Expr -> Int
    -- how many more arguments it takes
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(tyArity)(typ(e))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arity)  #364 (line in Coconut source)


def size(e: Expr) -> int:  #372 (line in Coconut source)
    """
    size :: Expr -> Int
    -- how many values are in it
    """  #376 (line in Coconut source)
    return e.size  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #372 (line in Coconut source)


def depth(e: Expr) -> int:  #380 (line in Coconut source)
    """
    depth :: Expr -> Int
    -- how deeply it's nested, where a function's arguments are next to each other
    """  #384 (line in Coconut source)
    return 1 + max(map(depth, unfoldApp(e))) if (_coconut.isinstance)(e, App) else 1  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(depth)  #380 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    def height(e: Expr) -> int:  #388 (line in Coconut source)
        """
    height :: Expr -> Int
    -- how deeply it's nested, one argument at a time
    """  #388 (line in Coconut source)

        if _coconut.isinstance(e, App):  #394 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #394 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #394 (line in Coconut source)
            return 1 + max(height(func), height(arg))  #394 (line in Coconut source)
        return 1  #395 (line in Coconut source)


# Parts:


else:  #388 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'int'})  #388 (line in Coconut source)
    def height(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    height :: Expr -> Int
    -- how deeply it's nested, one argument at a time
    """  #388 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        if not _coconut_match_check_3:  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, App):  #394 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, App, 'App', 2, data=False)  #394 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_16[0]  #394 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_16[1]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_match_check_3:  #394 (line in Coconut source)
                func = _coconut_match_set_name_func  #394 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #394 (line in Coconut source)

                return 1 + max(height(func), height(arg))  #394 (line in Coconut source)

        if not _coconut_match_check_3:  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_3 = True  #395 (line in Coconut source)
            if _coconut_match_check_3:  #395 (line in Coconut source)

                return 1  #395 (line in Coconut source)






        if _coconut_match_check_3 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def height', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




if TYPE_CHECKING:  #401 (line in Coconut source)
    def unfoldApp(e: Expr) -> _coconut.typing.Sequence[Expr]:  #401 (line in Coconut source)
        """
    unfoldApp :: Expr -> [Expr]
    -- a function and its arguments
    """  #401 (line in Coconut source)

        if _coconut.isinstance(e, App):  #407 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #407 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #407 (line in Coconut source)
            return [*unfoldApp(func), arg]  #407 (line in Coconut source)
        return [e,]  #408 (line in Coconut source)


else:  #401 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #401 (line in Coconut source)
    def unfoldApp(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #401 (line in Coconut source)
        """
    unfoldApp :: Expr -> [Expr]
    -- a function and its arguments
    """  #401 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #401 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #401 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #401 (line in Coconut source)
        if not _coconut_match_check_4:  #407 (line in Coconut source)
            if _coconut_match_args_len == 1:  #407 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, App):  #407 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, App, 'App', 2, data=False)  #407 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #407 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_18[0]  #407 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_18[1]  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_4 = True  #407 (line in Coconut source)
            if _coconut_match_check_4:  #407 (line in Coconut source)
                func = _coconut_match_set_name_func  #407 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #407 (line in Coconut source)

                return [*unfoldApp(func), arg]  #407 (line in Coconut source)

        if not _coconut_match_check_4:  #408 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #408 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_19  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_4 = True  #408 (line in Coconut source)
            if _coconut_match_check_4:  #408 (line in Coconut source)
                e = _coconut_match_set_name_e  #408 (line in Coconut source)

                return [e,]  #408 (line in Coconut source)



        if _coconut_match_check_4 is False:  #401 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unfoldApp', _coconut_match_args, _coconut_match_kwargs)  #401 (line in Coconut source)




if TYPE_CHECKING:  #411 (line in Coconut source)
    def subexprs(e: Expr) -> _coconut.typing.Sequence[Expr]:  #411 (line in Coconut source)
        """
    subexprs :: Expr -> [Expr]
    -- an expression and everything in it
    """  #411 (line in Coconut source)

        if _coconut.isinstance(e, App):  #417 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #417 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #417 (line in Coconut source)
            _coconut_case_e_0 = e  #417 (line in Coconut source)
            return [_coconut_case_e_0, *subexprs(func), *subexprs(arg)]  #417 (line in Coconut source)
        return [e,]  #418 (line in Coconut source)


else:  #411 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Expr]'})  #411 (line in Coconut source)
    def subexprs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)
        """
    subexprs :: Expr -> [Expr]
    -- an expression and everything in it
    """  #411 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #411 (line in Coconut source)
        if not _coconut_match_check_5:  #417 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #417 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #417 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #417 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, App):  #417 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_20  #417 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, App, 'App', 2, data=False)  #417 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #417 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_21[0]  #417 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_21[1]  #417 (line in Coconut source)
                        if not _coconut_match_kwargs:  #417 (line in Coconut source)
                            _coconut_match_check_5 = True  #417 (line in Coconut source)
            if _coconut_match_check_5:  #417 (line in Coconut source)
                e = _coconut_match_set_name_e  #417 (line in Coconut source)
                func = _coconut_match_set_name_func  #417 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #417 (line in Coconut source)

                return [e, *subexprs(func), *subexprs(arg)]  #417 (line in Coconut source)

        if not _coconut_match_check_5:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #418 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #418 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_22  #418 (line in Coconut source)
                if not _coconut_match_kwargs:  #418 (line in Coconut source)
                    _coconut_match_check_5 = True  #418 (line in Coconut source)
            if _coconut_match_check_5:  #418 (line in Coconut source)
                e = _coconut_match_set_name_e  #418 (line in Coconut source)

                return [e,]  #418 (line in Coconut source)



        if _coconut_match_check_5 is False:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def subexprs', _coconut_match_args, _coconut_match_kwargs)  #411 (line in Coconut source)




if TYPE_CHECKING:  #421 (line in Coconut source)
    def values(e: Expr) -> _coconut.typing.Sequence[Value]:  #421 (line in Coconut source)
        """
    values :: Expr -> [Expr]
    -- its constants and variables, in order
    """  #421 (line in Coconut source)

        if _coconut.isinstance(e, App):  #427 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #427 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #427 (line in Coconut source)
            return [*values(func), *values(arg)]  #427 (line in Coconut source)
        return [T.cast(Value, e),]  #428 (line in Coconut source)


else:  #421 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '_coconut.typing.Sequence[Value]'})  #421 (line in Coconut source)
    def values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """
    values :: Expr -> [Expr]
    -- its constants and variables, in order
    """  #421 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #421 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
        if not _coconut_match_check_6:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, App):  #427 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, App, 'App', 2, data=False)  #427 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_24[0]  #427 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_24[1]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_6 = True  #427 (line in Coconut source)
            if _coconut_match_check_6:  #427 (line in Coconut source)
                func = _coconut_match_set_name_func  #427 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #427 (line in Coconut source)

                return [*values(func), *values(arg)]  #427 (line in Coconut source)

        if not _coconut_match_check_6:  #428 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #428 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_25  #428 (line in Coconut source)
                if not _coconut_match_kwargs:  #428 (line in Coconut source)
                    _coconut_match_check_6 = True  #428 (line in Coconut source)
            if _coconut_match_check_6:  #428 (line in Coconut source)
                e = _coconut_match_set_name_e  #428 (line in Coconut source)

                return [T.cast(Value, e),]  #428 (line in Coconut source)



        if _coconut_match_check_6 is False:  #421 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def values', _coconut_match_args, _coconut_match_kwargs)  #421 (line in Coconut source)




def consts(e: Expr) -> _coconut.typing.Sequence[Value]:  #431 (line in Coconut source)
    return [v for v in values(e) if not v.isVar]  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consts)  #431 (line in Coconut source)


def vars(e: Expr) -> _coconut.typing.Sequence[Value]:  #434 (line in Coconut source)
    return [v for v in values(e) if v.isVar]  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vars)  #434 (line in Coconut source)


def _nub(es: _coconut.typing.Iterable[Expr]) -> _coconut.typing.Sequence[Expr]:  #437 (line in Coconut source)
    return sorted(frozenset(es), key=exprKey)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nub)  #437 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def nubSubexprs(e: Expr) -> _coconut.typing.Sequence[Expr]:  #440 (line in Coconut source)
    """
    nubSubexprs :: Expr -> [Expr]
    -- as subexprs, sorted and without repetitions, which the rest are too
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_nub)(subexprs(e))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubSubexprs)  #440 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def nubValues(e: Expr) -> _coconut.typing.Sequence[Expr]:  #448 (line in Coconut source)
    return _coconut_tail_call_of(_nub)(values(e))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubValues)  #448 (line in Coconut source)


def nubConsts(e: Expr) -> _coconut.typing.Sequence[Expr]:  #451 (line in Coconut source)
    return sorted(frozenset(consts(e)), key=((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key")))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubConsts)  #451 (line in Coconut source)


def nubVars(e: Expr) -> _coconut.typing.Sequence[Expr]:  #454 (line in Coconut source)
    return e.nubVars  #454 (line in Coconut source)


# Showing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubVars)  #454 (line in Coconut source)


def _show_type(e: Expr) -> str:  #460 (line in Coconut source)
    return (str(e.tp) if e.tp is not None  #461 (line in Coconut source)
        else "ill-typed # " + _ill_typed(e) + " #")  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_type)  #460 (line in Coconut source)


if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _ill_typed(e: Expr) -> str:  #466 (line in Coconut source)
        """Where an expression applies something to what it doesn't take."""  #466 (line in Coconut source)

        if _coconut.isinstance(e, App):  #469 (line in Coconut source)
            _coconut_case_func_3 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #469 (line in Coconut source)
            if _coconut_case_func_3.tp is None:  #469 (line in Coconut source)
                return _ill_typed(_coconut_case_func_3)  #469 (line in Coconut source)
        if _coconut.isinstance(e, App):  #470 (line in Coconut source)
            _coconut_case_arg_0 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #470 (line in Coconut source)
            if _coconut_case_arg_0.tp is None:  #470 (line in Coconut source)
                return _ill_typed(_coconut_case_arg_0)  #470 (line in Coconut source)
        if _coconut.isinstance(e, App):  #471 (line in Coconut source)
            _coconut_case_func_4 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #471 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #471 (line in Coconut source)
            return f"{_coconut_case_func_4.tp} $ {_coconut_case_arg_1.tp}"  #471 (line in Coconut source)
        return ""  #472 (line in Coconut source)


else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": 'str'})  #466 (line in Coconut source)
    def _ill_typed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)
        """Where an expression applies something to what it doesn't take."""  #466 (line in Coconut source)
        while True:  #466 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #466 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
            if not _coconut_match_check_7:  #469 (line in Coconut source)
                if not TYPE_CHECKING:  #469 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 1 else False  #469 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #469 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #469 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #469 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, App)):  #469 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, App, 'App', 2, data=False)  #469 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #469 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_27[0]  #469 (line in Coconut source)
                                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                                    _coconut_match_check_7 = True  #469 (line in Coconut source)
                    if _coconut_match_check_7:  #469 (line in Coconut source)
                        func = _coconut_match_set_name_func  #469 (line in Coconut source)
                        if func.tp is None:  #469 (line in Coconut source)

                            try:  #469 (line in Coconut source)
                                _coconut_tre_check_0 = _ill_typed is _coconut_recursive_func_0  #469 (line in Coconut source)
                            except _coconut.NameError:  #469 (line in Coconut source)
                                _coconut_tre_check_0 = False  #469 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #469 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (func,), {}  #469 (line in Coconut source)
                                continue  #469 (line in Coconut source)
                            else:  #469 (line in Coconut source)
                                return _coconut_tail_call_of(_ill_typed)(func)  #469 (line in Coconut source)

                        else:  #469 (line in Coconut source)
                            _coconut_match_check_7 = False  #469 (line in Coconut source)
                            if not TYPE_CHECKING:  #469 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 1 else False  #469 (line in Coconut source)

            if not _coconut_match_check_7:  #470 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #470 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #470 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[0]  #470 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_28, App)):  #470 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, App, 'App', 2, data=False)  #470 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #470 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_29[1]  #470 (line in Coconut source)
                                if not _coconut_match_kwargs:  #470 (line in Coconut source)
                                    _coconut_match_check_7 = True  #470 (line in Coconut source)
                    if _coconut_match_check_7:  #470 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #470 (line in Coconut source)
                        if arg.tp is None:  #470 (line in Coconut source)

                            try:  #470 (line in Coconut source)
                                _coconut_tre_check_0 = _ill_typed is _coconut_recursive_func_0  #470 (line in Coconut source)
                            except _coconut.NameError:  #470 (line in Coconut source)
                                _coconut_tre_check_0 = False  #470 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #470 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (arg,), {}  #470 (line in Coconut source)
                                continue  #470 (line in Coconut source)
                            else:  #470 (line in Coconut source)
                                return _coconut_tail_call_of(_ill_typed)(arg)  #470 (line in Coconut source)

                        else:  #470 (line in Coconut source)
                            _coconut_match_check_7 = False  #470 (line in Coconut source)
                            if not TYPE_CHECKING:  #470 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 1 else False  #470 (line in Coconut source)

            if not _coconut_match_check_7:  #471 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #471 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_args[0]  #471 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, App)):  #471 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, App, 'App', 2, data=False)  #471 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #471 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_31[0]  #471 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_31[1]  #471 (line in Coconut source)
                                if not _coconut_match_kwargs:  #471 (line in Coconut source)
                                    _coconut_match_check_7 = True  #471 (line in Coconut source)
                    if _coconut_match_check_7:  #471 (line in Coconut source)
                        func = _coconut_match_set_name_func  #471 (line in Coconut source)
                        arg = _coconut_match_set_name_arg  #471 (line in Coconut source)

                        return f"{func.tp} $ {arg.tp}"  #471 (line in Coconut source)

            if not _coconut_match_check_7:  #472 (line in Coconut source)
                if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                    if not _coconut_match_kwargs:  #472 (line in Coconut source)
                        _coconut_match_check_7 = True  #472 (line in Coconut source)
                if _coconut_match_check_7:  #472 (line in Coconut source)

                    return ""  #472 (line in Coconut source)



            if _coconut_match_check_7 is False:  #466 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _ill_typed', _coconut_match_args, _coconut_match_kwargs)  #466 (line in Coconut source)
            return None  #466 (line in Coconut source)

    _coconut_recursive_func_0 = _ill_typed  #466 (line in Coconut source)



@_coconut_tco  #475 (line in Coconut source)
def showExpr(e: Expr) -> str:  #475 (line in Coconut source)
    """
    showExpr :: Expr -> String
    -- without its type
    """  #479 (line in Coconut source)
    return _coconut_tail_call_of(showPrecExpr)(-1, e)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showExpr)  #475 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def showOpExpr(op: str, e: Expr) -> str:  #483 (line in Coconut source)
    """
    showOpExpr :: String -> Expr -> String
    -- as an operand of this operator
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(showPrecExpr)(prec(op) + 1, e)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showOpExpr)  #483 (line in Coconut source)


def _paren(needed: bool, s: str) -> str:  #491 (line in Coconut source)
    return f"({s})" if needed else s  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_paren)  #491 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def showPrecExpr(d: int, e: Expr) -> str:  #494 (line in Coconut source)
    """
    showPrecExpr :: Int -> Expr -> String
    -- in parentheses if it's an operator with a lower precedence than this
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_shown)(d, e.head.name, unfoldApp(e)[1:], e)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPrecExpr)  #494 (line in Coconut source)


if TYPE_CHECKING:  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    def _shown(d: int, name: str, args: _coconut.typing.Sequence[Expr], e: Expr) -> str:  #502 (line in Coconut source)
        """An expression with this precedence, from its first name and the arguments."""  #502 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #505 (line in Coconut source)
        _coconut_case_item_0 = args  #505 (line in Coconut source)
        if name == "_" and _coconut.bool():  #505 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #505 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #505 (line in Coconut source)
            return "_"  #505 (line in Coconut source)
        _coconut_case_item_1 = name  #506 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #506 (line in Coconut source)
        _coconut_case_item_2 = args  #506 (line in Coconut source)
        if _coconut.bool():  #507 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #506 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #507 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #507 (line in Coconut source)
            return (toPrefix(_coconut_case_name_0) if isInfixedPrefix(_coconut_case_name_0) else _paren(isInfix(_coconut_case_name_0), _coconut_case_name_0))  #507 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #509 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #510 (line in Coconut source)
            _coconut_where_p_0 = outernmostPrec(name)  #515 (line in Coconut source)
            return (toPrefix(name) if isInfixedPrefix(name)  #510 (line in Coconut source)
                else _paren(d > 0, name) if isNegativeLiteral(name)  #511 (line in Coconut source)
                else _paren(isInfix(name), name) if atomic(name)  #512 (line in Coconut source)
                else _paren(_coconut_where_p_0 is None or d > _coconut_where_p_0, name))  #513 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #516 (line in Coconut source)
        _coconut_case_item_3 = args  #516 (line in Coconut source)
        if name == ":" and _coconut.bool():  #516 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #516 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #516 (line in Coconut source)
            return _shown_list(d, *_unfold_end(e))  #516 (line in Coconut source)
        if len(args) > 1 and name == "," * (len(args) - 1):  #522 (line in Coconut source)
            return "(" + ",".join([showPrecExpr(0, arg) for arg in args]) + ")"  #523 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #524 (line in Coconut source)
        _coconut_case_item_4 = args  #524 (line in Coconut source)
        if name == "if" and _coconut.bool():  #524 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #524 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 3  #524 (line in Coconut source)
            p = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #524 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #524 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_4[2]  # pyright: ignore[reportGeneralTypeIssues]  #524 (line in Coconut source)
            return _paren(  #524 (line in Coconut source)
                d >= 0,  #525 (line in Coconut source)
                f"if {showPrecExpr(0, p)} then {showPrecExpr(0, _coconut_case_x_0)} else {showPrecExpr(0, _coconut_case_y_0)}")  #526 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #528 (line in Coconut source)
        _coconut_case_item_5 = args  #528 (line in Coconut source)
        if name == ",.." and _coconut.bool():  #528 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #528 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 3  #528 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #528 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #528 (line in Coconut source)
            z = _coconut_case_item_5[2]  # pyright: ignore[reportGeneralTypeIssues]  #528 (line in Coconut source)
            _coconut_where_comma_0, _coconut_where_dots_0 = (",", "..") if all(map(_dotted, [_coconut_case_x_1, _coconut_case_y_1, z])) else (", ", " .. ")  #530 (line in Coconut source)
            return f"[{_shown_at(_coconut_case_x_1)}{_coconut_where_comma_0}{_shown_at(_coconut_case_y_1)}{_coconut_where_dots_0}{_shown_at(z)}]"  #529 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #531 (line in Coconut source)
        _coconut_case_item_6 = args  #531 (line in Coconut source)
        if name == ",.." and _coconut.bool():  #531 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #531 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #531 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #531 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #531 (line in Coconut source)
            _coconut_where_comma_1, _coconut_where_dots_1 = (",", "..") if all(map(_dotted, [_coconut_case_x_2, _coconut_case_y_2])) else (", ", " ..")  #532 (line in Coconut source)
            return f"[{_shown_at(_coconut_case_x_2)}{_coconut_where_comma_1}{_shown_at(_coconut_case_y_2)}{_coconut_where_dots_1}]"  #531 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #533 (line in Coconut source)
        _coconut_case_item_7 = args  #533 (line in Coconut source)
        if name == ".." and _coconut.bool():  #533 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #533 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #533 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #533 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #533 (line in Coconut source)
            _coconut_where_dots_2 = ".." if _dotted(_coconut_case_x_3) and _dotted(_coconut_case_y_3) else " .. "  #534 (line in Coconut source)
            return f"[{_shown_at(_coconut_case_x_3)}{_coconut_where_dots_2}{_shown_at(_coconut_case_y_3)}]"  #533 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #535 (line in Coconut source)
        _coconut_case_item_8 = args  #535 (line in Coconut source)
        if name == ".." and _coconut.bool():  #535 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #535 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 1  #535 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #535 (line in Coconut source)
            return f"[{_shown_at(_coconut_case_x_4)}{'..' if _dotted(_coconut_case_x_4) else ' ..'}]"  #535 (line in Coconut source)
        _coconut_where_op_0 = name.removeprefix("_") or "_"  #547 (line in Coconut source)


        return (  #536 (line in Coconut source)
            _paren(  #537 (line in Coconut source)
                d > prec(_coconut_where_op_0),  #538 (line in Coconut source)
                f"{showOpExpr(_coconut_where_op_0, args[0])} {_coconut_where_op_0} {showOpExpr(_coconut_where_op_0, args[1])}"  #539 (line in Coconut source)
            ) if len(args) == 2 and isInfix(_coconut_where_op_0)  #540 (line in Coconut source)
            else f"({showOpExpr(_coconut_where_op_0, args[0])} {_coconut_where_op_0})" if len(args) == 1 and isInfix(_coconut_where_op_0)  #541 (line in Coconut source)
            else _paren(  #542 (line in Coconut source)
                d > 10,  #543 (line in Coconut source)
                f"{showPrecExpr(10, _without_last(e))} {showPrecExpr(11, args[-1])}"))  #544 (line in Coconut source)

else:  #502 (line in Coconut source)
    @_coconut_tco  #502 (line in Coconut source)
    @_coconut_match_params('0 d, name, args, e', {"d": 'int', "name": 'str', "args": '_coconut.typing.Sequence[Expr]', "e": 'Expr', "return": 'str'})  #502 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #502 (line in Coconut source)
        """An expression with this precedence, from its first name and the arguments."""  #502 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #502 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #502 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #502 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #502 (line in Coconut source)
        if not _coconut_match_check_8:  #505 (line in Coconut source)
            if _coconut_match_args_len == 4:  #505 (line in Coconut source)
                if _coconut_match_args[1] == "_":  #505 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2]  #505 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 0):  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_8 = True  #505 (line in Coconut source)
            if _coconut_match_check_8:  #505 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #505 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, "_", [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #505 (line in Coconut source)

                return "_"  #505 (line in Coconut source)

        if not _coconut_match_check_8:  #506 (line in Coconut source)
            if _coconut_match_args_len == 4:  #506 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[1], _coconut.str)) and (_coconut.len(_coconut_match_args[1]) >= 1) and (_coconut_match_args[1].startswith("_")):  #506 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2]  #506 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 0):  #506 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_args[1][1:]  #506 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_34  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_8 = True  #506 (line in Coconut source)
            if _coconut_match_check_8:  #506 (line in Coconut source)
                name = _coconut_match_set_name_name  #506 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #506 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, "_" + name, [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #506 (line in Coconut source)

                if isInfixedPrefix(name):  #507 (line in Coconut source)
                    return _coconut_tail_call_of(toPrefix)(name)  #507 (line in Coconut source)
                return _coconut_tail_call_of(_paren)(isInfix(name), name)  #507 (line in Coconut source)

        if not _coconut_match_check_8:  #509 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("d" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #509 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #509 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 0):  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_8 = True  #509 (line in Coconut source)
            if _coconut_match_check_8:  #509 (line in Coconut source)
                d = _coconut_match_set_name_d  #509 (line in Coconut source)
                name = _coconut_match_set_name_name  #509 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #509 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, name, [], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)

                _coconut_where_p_0 = outernmostPrec(name)  #515 (line in Coconut source)
                if isInfixedPrefix(name):  #510 (line in Coconut source)
                    return _coconut_tail_call_of(toPrefix)(name)  #510 (line in Coconut source)
                if isNegativeLiteral(name):  #511 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(d > 0, name)  #511 (line in Coconut source)
                if atomic(name):  #512 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(isInfix(name), name)  #512 (line in Coconut source)
                return _coconut_tail_call_of(_paren)(_coconut_where_p_0 is None or d > _coconut_where_p_0, name)  #513 (line in Coconut source)


        if not _coconut_match_check_8:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #516 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("d" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                if _coconut_match_args[1] == ":":  #516 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #516 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2]  #516 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #516 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #516 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_37  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_8 = True  #516 (line in Coconut source)
            if _coconut_match_check_8:  #516 (line in Coconut source)
                d = _coconut_match_set_name_d  #516 (line in Coconut source)
                e = _coconut_match_set_name_e  #516 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #516 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, ":", [_, _], e)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #516 (line in Coconut source)

                return _coconut_tail_call_of(_shown_list)(d, *_unfold_end(e))  #516 (line in Coconut source)

        if not _coconut_match_check_8:  #517 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #517 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("name" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[1]  #517 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[2]  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_8 = True  #517 (line in Coconut source)
            if _coconut_match_check_8:  #517 (line in Coconut source)
                name = _coconut_match_set_name_name  #517 (line in Coconut source)
                args = _coconut_match_set_name_args  #517 (line in Coconut source)
                if len(args) > 1 and name == "," * (len(args) - 1):  #522 (line in Coconut source)

                    return "(" + ",".join([showPrecExpr(0, arg) for arg in args]) + ")"  #523 (line in Coconut source)
                else:  #522 (line in Coconut source)
                    _coconut_match_check_8 = False  #517 (line in Coconut source)

        if not _coconut_match_check_8:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("d" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                if _coconut_match_args[1] == "if":  #524 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #524 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2]  #524 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 3):  #524 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_38[0]  #524 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38[1]  #524 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_38[2]  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_8 = True  #524 (line in Coconut source)
            if _coconut_match_check_8:  #524 (line in Coconut source)
                d = _coconut_match_set_name_d  #524 (line in Coconut source)
                p = _coconut_match_set_name_p  #524 (line in Coconut source)
                x = _coconut_match_set_name_x  #524 (line in Coconut source)
                y = _coconut_match_set_name_y  #524 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #524 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(d, "if", [p, x, y], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #524 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(  #524 (line in Coconut source)
                    d >= 0,  #525 (line in Coconut source)
                    f"if {showPrecExpr(0, p)} then {showPrecExpr(0, x)} else {showPrecExpr(0, y)}")  #526 (line in Coconut source)

        if not _coconut_match_check_8:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #528 (line in Coconut source)
            if _coconut_match_args_len == 4:  #528 (line in Coconut source)
                if _coconut_match_args[1] == ",..":  #528 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2]  #528 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 3):  #528 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_39[0]  #528 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_39[1]  #528 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_39[2]  #528 (line in Coconut source)
                        if not _coconut_match_kwargs:  #528 (line in Coconut source)
                            _coconut_match_check_8 = True  #528 (line in Coconut source)
            if _coconut_match_check_8:  #528 (line in Coconut source)
                x = _coconut_match_set_name_x  #528 (line in Coconut source)
                y = _coconut_match_set_name_y  #528 (line in Coconut source)
                z = _coconut_match_set_name_z  #528 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #528 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ",..", [x, y, z], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #528 (line in Coconut source)

                _coconut_where_comma_0, _coconut_where_dots_0 = (",", "..") if all(map(_dotted, [x, y, z])) else (", ", " .. ")  #530 (line in Coconut source)
                return f"[{_shown_at(x)}{_coconut_where_comma_0}{_shown_at(y)}{_coconut_where_dots_0}{_shown_at(z)}]"  #529 (line in Coconut source)


        if not _coconut_match_check_8:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #531 (line in Coconut source)
            if _coconut_match_args_len == 4:  #531 (line in Coconut source)
                if _coconut_match_args[1] == ",..":  #531 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2]  #531 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 2):  #531 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_40[0]  #531 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_40[1]  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_8 = True  #531 (line in Coconut source)
            if _coconut_match_check_8:  #531 (line in Coconut source)
                x = _coconut_match_set_name_x  #531 (line in Coconut source)
                y = _coconut_match_set_name_y  #531 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #531 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ",..", [x, y], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #531 (line in Coconut source)

                _coconut_where_comma_1, _coconut_where_dots_1 = (",", "..") if all(map(_dotted, [x, y])) else (", ", " ..")  #532 (line in Coconut source)
                return f"[{_shown_at(x)}{_coconut_where_comma_1}{_shown_at(y)}{_coconut_where_dots_1}]"  #531 (line in Coconut source)


        if not _coconut_match_check_8:  #533 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #533 (line in Coconut source)
            if _coconut_match_args_len == 4:  #533 (line in Coconut source)
                if _coconut_match_args[1] == "..":  #533 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2]  #533 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 2):  #533 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_41[0]  #533 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_41[1]  #533 (line in Coconut source)
                        if not _coconut_match_kwargs:  #533 (line in Coconut source)
                            _coconut_match_check_8 = True  #533 (line in Coconut source)
            if _coconut_match_check_8:  #533 (line in Coconut source)
                x = _coconut_match_set_name_x  #533 (line in Coconut source)
                y = _coconut_match_set_name_y  #533 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types)):  #533 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, "..", [x, y], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #533 (line in Coconut source)

                _coconut_where_dots_2 = ".." if _dotted(x) and _dotted(y) else " .. "  #534 (line in Coconut source)
                return f"[{_shown_at(x)}{_coconut_where_dots_2}{_shown_at(y)}]"  #533 (line in Coconut source)


        if not _coconut_match_check_8:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #535 (line in Coconut source)
            if _coconut_match_args_len == 4:  #535 (line in Coconut source)
                if _coconut_match_args[1] == "..":  #535 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2]  #535 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 1):  #535 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_8 = True  #535 (line in Coconut source)
            if _coconut_match_check_8:  #535 (line in Coconut source)
                x = _coconut_match_set_name_x  #535 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #535 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, "..", [x], _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #535 (line in Coconut source)

                return f"[{_shown_at(x)}{'..' if _dotted(x) else ' ..'}]"  #535 (line in Coconut source)

        if not _coconut_match_check_8:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #536 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("e" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #536 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("name")  #536 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #536 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("e")  #536 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_43  #536 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_44  #536 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_45  #536 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_46  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_8 = True  #536 (line in Coconut source)
            if _coconut_match_check_8:  #536 (line in Coconut source)
                d = _coconut_match_set_name_d  #536 (line in Coconut source)
                name = _coconut_match_set_name_name  #536 (line in Coconut source)
                args = _coconut_match_set_name_args  #536 (line in Coconut source)
                e = _coconut_match_set_name_e  #536 (line in Coconut source)

                _coconut_where_op_0 = name.removeprefix("_") or "_"  #547 (line in Coconut source)


                if len(args) == 2 and isInfix(_coconut_where_op_0):  #540 (line in Coconut source)
                    return _coconut_tail_call_of(_paren)(  #537 (line in Coconut source)
                            d > prec(_coconut_where_op_0),  #538 (line in Coconut source)
                            f"{showOpExpr(_coconut_where_op_0, args[0])} {_coconut_where_op_0} {showOpExpr(_coconut_where_op_0, args[1])}")  #539 (line in Coconut source)
                if len(args) == 1 and isInfix(_coconut_where_op_0):  #541 (line in Coconut source)
                    return f"({showOpExpr(_coconut_where_op_0, args[0])} {_coconut_where_op_0})"  #541 (line in Coconut source)
                return _coconut_tail_call_of(_paren)(  #542 (line in Coconut source)
                        d > 10,  #543 (line in Coconut source)
                        f"{showPrecExpr(10, _without_last(e))} {showPrecExpr(11, args[-1])}")  #544 (line in Coconut source)


        if _coconut_match_check_8 is False:  #502 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #502 (line in Coconut source)




@_coconut_tco  #550 (line in Coconut source)
def _shown_at(e: Expr) -> str:  #550 (line in Coconut source)
    return _coconut_tail_call_of(showPrecExpr)(0, e)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_at)  #550 (line in Coconut source)


if TYPE_CHECKING:  #553 (line in Coconut source)
    def _without_last(e: Expr) -> Expr:  #553 (line in Coconut source)
        """A function with all of its arguments but the last."""  #553 (line in Coconut source)

        if _coconut.isinstance(e, App):  #556 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #556 (line in Coconut source)
            return func  #556 (line in Coconut source)
        return e  #557 (line in Coconut source)


else:  #553 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Expr'})  #553 (line in Coconut source)
    def _without_last(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)
        """A function with all of its arguments but the last."""  #553 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #553 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
        if not _coconut_match_check_9:  #556 (line in Coconut source)
            if _coconut_match_args_len == 1:  #556 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, App):  #556 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, App, 'App', 2, data=False)  #556 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #556 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_48[0]  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_9 = True  #556 (line in Coconut source)
            if _coconut_match_check_9:  #556 (line in Coconut source)
                func = _coconut_match_set_name_func  #556 (line in Coconut source)

                return func  #556 (line in Coconut source)

        if not _coconut_match_check_9:  #557 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #557 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #557 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_49  #557 (line in Coconut source)
                if not _coconut_match_kwargs:  #557 (line in Coconut source)
                    _coconut_match_check_9 = True  #557 (line in Coconut source)
            if _coconut_match_check_9:  #557 (line in Coconut source)
                e = _coconut_match_set_name_e  #557 (line in Coconut source)

                return e  #557 (line in Coconut source)



        if _coconut_match_check_9 is False:  #553 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _without_last', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)




def _dotted(e: Expr) -> bool:  #560 (line in Coconut source)
    """Whether .. can be next to an expression, which it can't next to a constructor."""  #561 (line in Coconut source)
    return e.head is e and (  #562 (line in Coconut source)
        e.head.name[0].isnumeric() or e.head.name[0].islower() or e.head.name[0] in "_'")  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dotted)  #560 (line in Coconut source)


if TYPE_CHECKING:  #567 (line in Coconut source)
    def _unfold_end(e: Expr) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[Expr], Expr]):  #567 (line in Coconut source)
        """What's joined with :, and what follows it."""  #567 (line in Coconut source)

        if _coconut.isinstance(e, App) and _coconut.bool():  #570 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #570 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, App)  #570 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_9))[0]  #570 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, Value)  #570 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(Value)(_coconut_case_item_10))[0]  #570 (line in Coconut source)
            assert _coconut_case_item_11 == ":"  #570 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_9))[1]  #570 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #570 (line in Coconut source)
            _coconut_where_xs_0, _coconut_where_end_0 = _unfold_end(rest)  #571 (line in Coconut source)
            return ([x, *_coconut_where_xs_0], _coconut_where_end_0)  #570 (line in Coconut source)

        return ([], e)  #572 (line in Coconut source)


else:  #567 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": '(_coconut.typing.Tuple[_coconut.typing.Sequence[Expr], Expr])'})  #567 (line in Coconut source)
    def _unfold_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #567 (line in Coconut source)
        """What's joined with :, and what follows it."""  #567 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #567 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #567 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #567 (line in Coconut source)
        if not _coconut_match_check_10:  #570 (line in Coconut source)
            if _coconut_match_args_len == 1:  #570 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #570 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, App):  #570 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, App, 'App', 2, data=False)  #570 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #570 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51[0]  #570 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_51[1]  #570 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_52, App):  #570 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, App, 'App', 2, data=False)  #570 (line in Coconut source)
                            if _coconut_match_temp_53 is not None:  #570 (line in Coconut source)
                                _coconut_match_temp_54 = _coconut_match_temp_53[0]  #570 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_53[1]  #570 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_54, Value):  #570 (line in Coconut source)
                                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Value, 'Value', 1, data=False)  #570 (line in Coconut source)
                                    if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_55[0] == ":"):  #570 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #570 (line in Coconut source)
                                            _coconut_match_check_10 = True  #570 (line in Coconut source)
            if _coconut_match_check_10:  #570 (line in Coconut source)
                x = _coconut_match_set_name_x  #570 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #570 (line in Coconut source)

                _coconut_where_xs_0, _coconut_where_end_0 = _unfold_end(rest)  #571 (line in Coconut source)
                return ([x, *_coconut_where_xs_0], _coconut_where_end_0)  #570 (line in Coconut source)


        if not _coconut_match_check_10:  #572 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #572 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_56  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_10 = True  #572 (line in Coconut source)
            if _coconut_match_check_10:  #572 (line in Coconut source)
                e = _coconut_match_set_name_e  #572 (line in Coconut source)

                return ([], e)  #572 (line in Coconut source)



        if _coconut_match_check_10 is False:  #567 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfold_end', _coconut_match_args, _coconut_match_kwargs)  #567 (line in Coconut source)




if TYPE_CHECKING:  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    def _shown_list(d: int, xs: _coconut.typing.Sequence[Expr], end: Expr) -> str:  #575 (line in Coconut source)
        """A list of these, and then this, which may be a string."""  #575 (line in Coconut source)

        if _coconut.isinstance(end, Value) and _coconut.bool():  #578 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(Value)(end))[0]  #578 (line in Coconut source)
            assert _coconut_case_item_12 == "[]"  #578 (line in Coconut source)
            return "[" + ",".join(map(_shown_at, xs)) + "]"  #578 (line in Coconut source)
        if _coconut.isinstance(end, Value) and _coconut.bool():  #579 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(Value)(end))[0]  #579 (line in Coconut source)
            assert _coconut_case_item_13 == '""'  #579 (line in Coconut source)
            if isConst(xs[-1]):  #579 (line in Coconut source)
                _coconut_where_chars_0 = [*takewhile(isConst, reversed(xs)),][::-1]  #585 (line in Coconut source)
                _coconut_where_others_0 = [*xs[:len(xs) - len(_coconut_where_chars_0)],]  #586 (line in Coconut source)
                _coconut_where_text_0 = "".join([c.head.name[1:-1] for c in _coconut_where_chars_0])  #587 (line in Coconut source)
                return (_paren(  #580 (line in Coconut source)
                        _coconut_where_others_0 != [] and d > prec(":"),  #581 (line in Coconut source)
                        "".join([showOpExpr(":", x) + ":" for x in _coconut_where_others_0]) + f'"{_coconut_where_text_0}"'))  #582 (line in Coconut source)

        return _paren(  #588 (line in Coconut source)
            d > prec(":"), ":".join([showOpExpr(":", x) for x in [*xs, end]]))  #589 (line in Coconut source)


else:  #575 (line in Coconut source)
    @_coconut_tco  #575 (line in Coconut source)
    @_coconut_match_params('0 d, xs, end', {"d": 'int', "xs": '_coconut.typing.Sequence[Expr]', "end": 'Expr', "return": 'str'})  #575 (line in Coconut source)
    def _shown_list(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)
        """A list of these, and then this, which may be a string."""  #575 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #575 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
        if not _coconut_match_check_11:  #578 (line in Coconut source)
            if not TYPE_CHECKING:  #578 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[2], Value)) if _coconut_match_args_len == 3 else False  #578 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #578 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #578 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[1]  #578 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2]  #578 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_57, Value)):  #578 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Value, 'Value', 1, data=False)  #578 (line in Coconut source)
                        if (_coconut_match_temp_58 is not None) and (_coconut_match_temp_58[0] == "[]"):  #578 (line in Coconut source)
                            if not _coconut_match_kwargs:  #578 (line in Coconut source)
                                _coconut_match_check_11 = True  #578 (line in Coconut source)
                if _coconut_match_check_11:  #578 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #578 (line in Coconut source)

                    return "[" + ",".join(map(_shown_at, xs)) + "]"  #578 (line in Coconut source)

        if not _coconut_match_check_11:  #579 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #579 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("d" not in _coconut_match_kwargs) and ("xs" not in _coconut_match_kwargs):  #579 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_args[0]  #579 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[1]  #579 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2]  #579 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_59, Value)):  #579 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Value, 'Value', 1, data=False)  #579 (line in Coconut source)
                        if (_coconut_match_temp_60 is not None) and (_coconut_match_temp_60[0] == '""'):  #579 (line in Coconut source)
                            if not _coconut_match_kwargs:  #579 (line in Coconut source)
                                _coconut_match_check_11 = True  #579 (line in Coconut source)
                if _coconut_match_check_11:  #579 (line in Coconut source)
                    d = _coconut_match_set_name_d  #579 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #579 (line in Coconut source)
                    if isConst(xs[-1]):  #579 (line in Coconut source)

                        _coconut_where_chars_0 = [*takewhile(isConst, reversed(xs)),][::-1]  #585 (line in Coconut source)
                        _coconut_where_others_0 = [*xs[:len(xs) - len(_coconut_where_chars_0)],]  #586 (line in Coconut source)
                        _coconut_where_text_0 = "".join([c.head.name[1:-1] for c in _coconut_where_chars_0])  #587 (line in Coconut source)
                        return _coconut_tail_call_of(_paren)(  #580 (line in Coconut source)
                                _coconut_where_others_0 != [] and d > prec(":"),  #581 (line in Coconut source)
                                "".join([showOpExpr(":", x) + ":" for x in _coconut_where_others_0]) + f'"{_coconut_where_text_0}"')  #582 (line in Coconut source)

                    else:  #579 (line in Coconut source)
                        _coconut_match_check_11 = False  #579 (line in Coconut source)

        if not _coconut_match_check_11:  #588 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("end" in _coconut_match_kwargs)):  #588 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #588 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #588 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("end")  #588 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_61  #588 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_62  #588 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_63  #588 (line in Coconut source)
                if not _coconut_match_kwargs:  #588 (line in Coconut source)
                    _coconut_match_check_11 = True  #588 (line in Coconut source)
            if _coconut_match_check_11:  #588 (line in Coconut source)
                d = _coconut_match_set_name_d  #588 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #588 (line in Coconut source)
                end = _coconut_match_set_name_end  #588 (line in Coconut source)

                return _coconut_tail_call_of(_paren)(  #588 (line in Coconut source)
                    d > prec(":"), ":".join([showOpExpr(":", x) for x in [*xs, end]]))  #589 (line in Coconut source)



        if _coconut_match_check_11 is False:  #575 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown_list', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)




__all__ = [  #593 (line in Coconut source)
    "App",  #594 (line in Coconut source)
    "applied",  #595 (line in Coconut source)
    "applyAll",  #596 (line in Coconut source)
    "arity",  #597 (line in Coconut source)
    "complexityKey",  #598 (line in Coconut source)
    "consts",  #599 (line in Coconut source)
    "depth",  #600 (line in Coconut source)
    "eval",  #601 (line in Coconut source)
    "evaluate",  #602 (line in Coconut source)
    "evl",  #603 (line in Coconut source)
    "Expr",  #604 (line in Coconut source)
    "exprKey",  #605 (line in Coconut source)
    "hasVar",  #606 (line in Coconut source)
    "height",  #607 (line in Coconut source)
    "isApp",  #608 (line in Coconut source)
    "isConst",  #609 (line in Coconut source)
    "isFun",  #610 (line in Coconut source)
    "isGround",  #611 (line in Coconut source)
    "isIllTyped",  #612 (line in Coconut source)
    "isValue",  #613 (line in Coconut source)
    "isVar",  #614 (line in Coconut source)
    "isWellTyped",  #615 (line in Coconut source)
    "mtyp",  #616 (line in Coconut source)
    "nubConsts",  #617 (line in Coconut source)
    "nubSubexprs",  #618 (line in Coconut source)
    "nubValues",  #619 (line in Coconut source)
    "nubVars",  #620 (line in Coconut source)
    "showExpr",  #621 (line in Coconut source)
    "showOpExpr",  #622 (line in Coconut source)
    "showPrecExpr",  #623 (line in Coconut source)
    "size",  #624 (line in Coconut source)
    "subexprs",  #625 (line in Coconut source)
    "typ",  #626 (line in Coconut source)
    "undefinedVar",  #627 (line in Coconut source)
    "unfoldApp",  #628 (line in Coconut source)
    "val",  #629 (line in Coconut source)
    "Value",  #630 (line in Coconut source)
    "value",  #631 (line in Coconut source)
    "values",  #632 (line in Coconut source)
    "var",  #633 (line in Coconut source)
    "vars"]  #634 (line in Coconut source)
