#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa62be1e7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Speculate/Testing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Testing: what Speculate does with expressions: it evaluates them
for many values of their variables, and unifies them.

Haskell passes the instances and the number of tests to every function that
tests something; here a Testing has them, and remembers what expressions gave.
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
from fractions import Fraction as _Fraction  #10 (line in Coconut source)

from prelude.base.masking import _masked  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
import prelude.Data.Express as _Express  #14 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Express")  # NOQA (most of it is for the modules below too)  #15 (line in Coconut source)
from prelude.Data.Express import *  # NOQA (most of it is for the modules below too)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (most of it is for the modules below too)  #15 (line in Coconut source)
from prelude.Data.Express.Utils import asTypeRep  #16 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #16 (line in Coconut source)
from prelude.Data.Express.Utils import typeFromRep  #16 (line in Coconut source)
from prelude.Data.Express.Instances import _COMPARISONS  #21 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #22 (line in Coconut source)
from prelude.Test.LeanCheck.Core import asTiers  #23 (line in Coconut source)
from prelude.Test.LeanCheck.Core import flattenT  #23 (line in Coconut source)
from prelude.Test.LeanCheck.Core import products  #23 (line in Coconut source)
from prelude.Test.LeanCheck.Core import Tiered  #23 (line in Coconut source)
from prelude.Test.LeanCheck.Core import tiers  #23 (line in Coconut source)
from prelude.Test.LeanCheck.Function import areEqualFor  #24 (line in Coconut source)
from prelude.Test.LeanCheck.Function import compareFor  #24 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)


# Instances:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)

def mkListable(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_0]], tp: TypeForm[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[Expr]:  #31 (line in Coconut source)
    """
    mkListable :: (Typeable a, Show a) => [[a]] -> [Expr]
    -- the values of a type to test with, in tiers
    """  #35 (line in Coconut source)
    return [Value("tiers", asTypeRep(tp), asTiers(xss)),]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkListable)  #31 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def reifyListable(tp: T.Any) -> _coconut.typing.Sequence[Expr]:  #39 (line in Coconut source)
    """
    reifyListable :: (Typeable a, Show a, Listable a) => a -> [Expr]
    -- LeanCheck's tiers, which are used for any type without others, except
    --  that there are no variables of a function's type without this
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(mkListable)(tiers(tp), tp)  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyListable)  #39 (line in Coconut source)


def reifyInstances(tp: T.Any) -> _coconut.typing.Sequence[Expr]:  #48 (line in Coconut source)
    """
    reifyInstances :: (Typeable a, Listable a, Show a, Eq a, Ord a, Name a) => a -> [Expr]
    -- everything about a type, which only functions' types need: those are
    --  compared by what they give for the first 60 arguments
    """  #53 (line in Coconut source)
    _coconut_where_t_0 = asTypeRep(tp)  #65 (line in Coconut source)
    _coconut_where_typed__0 = lambda f: _Typed(f, _coconut_where_t_0)  #66 (line in Coconut source)


    return [  #54 (line in Coconut source)
        *reifyListable(tp), *([  #55 (line in Coconut source)
                *mkEq(lambda f, g: areEqualFor(60, _coconut_where_typed__0(f), _coconut_where_typed__0(g)), tp),  #58 (line in Coconut source)
                *mkOrd(lambda f, g: compareFor(60, _coconut_where_typed__0(f), _coconut_where_typed__0(g)), tp)  #59 (line in Coconut source)
            ] if isFunTy(_coconut_where_t_0)  #60 (line in Coconut source)
            else reifyEqOrd(tp)),  #61 (line in Coconut source)
        *reifyName(tp)]  #63 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reifyInstances)  #48 (line in Coconut source)


class _Typed(_coconut.NamedTuple("_Typed", [("func", 'T.Any'), ("tp", 'TypeRep')])):  #69 (line in Coconut source)
    """A function that says what type its arguments have."""  #70 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('func', 'tp')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        func: T.Any  #69 (line in Coconut source)
        tp: TypeRep  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, tp,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __call__(self, x: T.Any) -> T.Any:  #72 (line in Coconut source)
        _coconut_where_result_0 = self.func(x)  #75 (line in Coconut source)

        return (_Typed(_coconut_where_result_0, self.tp.args[1]) if isFunTy(self.tp.args[1]) else _coconut_where_result_0)  #73 (line in Coconut source)


    def __argumentTypes__(self) -> _coconut.typing.Sequence[T.Any]:  #77 (line in Coconut source)
        return [typeFromRep(self.tp.args[0]),]  #77 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'tp'))  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def lookupTiers(instances: Instances, t: TypeRep) -> _coconut.typing.Optional[Tiered[T.Any]]:  #80 (line in Coconut source)
    """
    lookupTiers :: Instances -> Expr -> [[Expr]]
    -- a type's values, or None if they aren't known
    """  #84 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((  #85 (line in Coconut source)
            i.head.value for i in instances  #87 (line in Coconut source)
            if i.head.name == "tiers" and i.tp == t),  #88 (line in Coconut source)
        None)) is None:  #90 (line in Coconut source)
        return _coconut_tail_call_of(_tiers_of)(t)  #91 (line in Coconut source)
    return __coconut_none_coalesce_0__  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupTiers)  #80 (line in Coconut source)


def _tiers_of(t: TypeRep) -> _coconut.typing.Optional[Tiered[T.Any]]:  #94 (line in Coconut source)
    _coconut_where_found_0 = safe_call(lambda: ident(tiers(typeFromRep(t)), side_effect=((lambda _coconut_obj: _coconut_obj.at(0)) if TYPE_CHECKING else _coconut.operator.methodcaller("at", 0))))  #98 (line in Coconut source)


    # Testing:


    #: the rows that are tried first, since most expressions aren't equal
    return (None if isFunTy(t) or t.tycon is T.Any or _coconut_where_found_0.error is not None  #95 (line in Coconut source)
        else _coconut_where_found_0.result)  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tiers_of)  #94 (line in Coconut source)


_FEW = 30  #105 (line in Coconut source)


class _Raised():  #108 (line in Coconut source)
    """What a function that raised an error gave, which isn't equal to anything."""  #109 (line in Coconut source)


_raised: T.Any = _Raised()  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


if TYPE_CHECKING:  #115 (line in Coconut source)
    _Column = _coconut.TypeAliasType("_Column", '(_coconut.typing.Tuple[T.List[T.Any], bool])')  # type: _coconut.typing.TypeAlias  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    _Column = _coconut_type_alias('_Column', '(_coconut.typing.Tuple[T.List[T.Any], bool])', _coconut.globals())  #115 (line in Coconut source)



class Testing():  #118 (line in Coconut source)
    """
    The instances that say how values are compared and which to test with, and how many
    tests it takes to believe something. What expressions give is kept in columns, with a
    row for each choice of the values of some variables.
    """  #123 (line in Coconut source)

    #: pytest shouldn't run this
    __test__ = False  #126 (line in Coconut source)

    def __init__(self, instances: Instances, maxTests: int) -> None:  #128 (line in Coconut source)
        self.instances: _coconut.typing.Sequence[Expr] = [*instances,]  #129 (line in Coconut source)
        self.maxTests: int = maxTests  #130 (line in Coconut source)
        self.tiersFor: _coconut.typing.Callable[[TypeRep], _coconut.typing.Optional[Tiered[T.Any]]] = memoize(  #131 (line in Coconut source)
            _coconut_partial(lookupTiers, self.instances))  #132 (line in Coconut source)
        self.comparison: _coconut.typing.Callable[[str, TypeRep], _coconut.typing.Optional[Expr]] = memoize(  #134 (line in Coconut source)
            lambda op, t: _or_none(lookupComparison(op, t, self.instances)))  #135 (line in Coconut source)
        self.values: _coconut.typing.Callable[[_coconut.typing.Sequence[Expr]], T.Mapping[Expr, T.List[T.Any]]] = memoize(  #137 (line in Coconut source)
            self._values)  #138 (line in Coconut source)
        self.few: _coconut.typing.Callable[[Expr, _coconut.typing.Sequence[Expr]], _Column] = memoize(2**17)(  #140 (line in Coconut source)
            lambda e, vs: self._column(self.few, slice(_FEW), e, vs))  #141 (line in Coconut source)
        self.more: _coconut.typing.Callable[[Expr, _coconut.typing.Sequence[Expr]], _Column] = memoize(2**14)(  #143 (line in Coconut source)
            lambda e, vs: self._column(self.more, slice(_FEW, None), e, vs))  #144 (line in Coconut source)


    def _values(self, vs: _coconut.typing.Sequence[Expr]) -> T.Mapping[Expr, T.List[T.Any]]:  #147 (line in Coconut source)
        """Values for these variables, in as many rows as there are tests."""  #148 (line in Coconut source)
        _coconut_where_rows_0 = (  #150 (line in Coconut source)
            (list)(  #154 (line in Coconut source)
            _coconut_iter_getitem(((flattenT)(  #152 (line in Coconut source)
            products((((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := self.tiersFor(typ(v))) else asTiers([]) if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else asTiers([]) if (__coconut_none_coalesce_1__ := self.tiersFor(typ(v))) is None else __coconut_none_coalesce_1__) for v in vs)))), (_coconut.slice(None,  #151 (line in Coconut source)
            self.maxTests)))))  #153 (line in Coconut source)

        return {v: [row[n] for row in _coconut_where_rows_0] for n, v in enumerate(vs)}  #149 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def _column(  #157 (line in Coconut source)
        self,  #158 (line in Coconut source)
        columns: _coconut.typing.Callable[[Expr, _coconut.typing.Sequence[Expr]], _Column],  #159 (line in Coconut source)
        rows: slice,  #160 (line in Coconut source)
        e: Expr,  #161 (line in Coconut source)
        vs: _coconut.typing.Sequence[Expr]  #162 (line in Coconut source)
        ) -> _Column:  #163 (line in Coconut source)
        if e.isVar:  #165 (line in Coconut source)
            return (self.values(vs)[e][rows], False)  #165 (line in Coconut source)
        if e.nargs == 0:  #166 (line in Coconut source)
            return ([e.head.value,] * self._count(vs, rows), False)  #166 (line in Coconut source)
        return _coconut_tail_call_of(_applied)(  #167 (line in Coconut source)
                e,  #168 (line in Coconut source)
                [columns(arg, vs) for arg in unfoldApp(e)[1:]], (  #169 (line in Coconut source)
                    columns(e.head, vs)[0] if e.head.isVar or e.nargs != e.head.arity  #171 (line in Coconut source)
                    else None))  #172 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def _count(self, vs: _coconut.typing.Sequence[Expr], rows: slice) -> int:  #177 (line in Coconut source)
        """How many rows there are, which is one without variables."""  #178 (line in Coconut source)
        return _coconut_tail_call_of(len)(range(len(self.values(vs)[vs[0]]) if vs else 1)[rows])  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def _holds(  #181 (line in Coconut source)
        self,  #182 (line in Coconut source)
        test: _coconut.typing.Callable[[_coconut.typing.Callable[[Expr, _coconut.typing.Sequence[Expr]], _Column]], bool]  #183 (line in Coconut source)
        ) -> bool:  #184 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            return test(self.few) and (self.maxTests <= _FEW or test(self.more))  #185 (line in Coconut source)
        else:  #185 (line in Coconut source)
            _coconut_tail_operand_0 = test(self.few)  #185 (line in Coconut source)
            if not _coconut_tail_operand_0:  #185 (line in Coconut source)
                return _coconut_tail_operand_0  #185 (line in Coconut source)
            _coconut_tail_operand_0 = self.maxTests <= _FEW  #185 (line in Coconut source)
            if _coconut_tail_operand_0:  #185 (line in Coconut source)
                return _coconut_tail_operand_0  #185 (line in Coconut source)
            return _coconut_tail_call_of(test)(self.more)  #185 (line in Coconut source)



    @_coconut_tco  #187 (line in Coconut source)
    def compares(self, op: str, x: Expr, y: Expr) -> bool:  #187 (line in Coconut source)
        """Whether a comparison is true in every test."""  #188 (line in Coconut source)
        _coconut_where_compare_0 = self.comparison(op, typ(x))  #192 (line in Coconut source)
        _coconut_where_vs_0 = _vars_together(x, y)  #193 (line in Coconut source)

        if TYPE_CHECKING:  #189 (line in Coconut source)
            return _coconut_where_compare_0 is not None and x.tp == y.tp and self._holds(  #189 (line in Coconut source)
                lambda columns: _all_true(_coconut_where_compare_0, columns(x, _coconut_where_vs_0), columns(y, _coconut_where_vs_0)))  #190 (line in Coconut source)
        else:  #189 (line in Coconut source)
            if not (_coconut_where_compare_0 is not None):  #189 (line in Coconut source)
                return False  #189 (line in Coconut source)
            _coconut_tail_operand_1 = x.tp == y.tp  #189 (line in Coconut source)
            if not _coconut_tail_operand_1:  #189 (line in Coconut source)
                return _coconut_tail_operand_1  #189 (line in Coconut source)
            return _coconut_tail_call_of(self._holds)(  #189 (line in Coconut source)
                lambda columns: _all_true(_coconut_where_compare_0, columns(x, _coconut_where_vs_0), columns(y, _coconut_where_vs_0)))  #190 (line in Coconut source)



    @_coconut_tco  #195 (line in Coconut source)
    def equal(self, x: Expr, y: Expr) -> bool:  #195 (line in Coconut source)
        """
        equal :: Instances -> Int -> Expr -> Expr -> Bool
        -- whether two expressions give the same in every test. One that
        --  raises an error isn't equal to anything, not even itself.
        """  #200 (line in Coconut source)
        return _coconut_tail_call_of(self.compares)("==", x, y)  #201 (line in Coconut source)


    @_coconut_tco  #203 (line in Coconut source)
    def lessOrEqual(self, x: Expr, y: Expr) -> bool:  #203 (line in Coconut source)
        """
        lessOrEqual :: Instances -> Int -> Expr -> Expr -> Bool
        """  #206 (line in Coconut source)
        return _coconut_tail_call_of(self.compares)("<=", x, y)  #207 (line in Coconut source)


    @_coconut_tco  #209 (line in Coconut source)
    def less(self, x: Expr, y: Expr) -> bool:  #209 (line in Coconut source)
        """
        less :: Instances -> Int -> Expr -> Expr -> Bool
        """  #212 (line in Coconut source)
        return _coconut_tail_call_of(self.compares)("<", x, y)  #213 (line in Coconut source)


    @_coconut_tco  #215 (line in Coconut source)
    def condEqual(self, condition: Expr, x: Expr, y: Expr) -> bool:  #215 (line in Coconut source)
        """
        condEqual :: Instances -> Int -> Expr -> Expr -> Expr -> Bool
        -- whether two expressions give the same whenever another is true
        """  #219 (line in Coconut source)
        _coconut_where_compare_1 = self.comparison("==", typ(x))  #225 (line in Coconut source)
        _coconut_where_vs_1 = _vars_together(condition, x, y)  #226 (line in Coconut source)

        if not (_coconut_where_compare_1 is not None):  #220 (line in Coconut source)
            return False  #220 (line in Coconut source)
        return _coconut_tail_call_of(self._holds)(  #220 (line in Coconut source)
            lambda columns: _implied(  #221 (line in Coconut source)
                _coconut_where_compare_1, columns(condition, _coconut_where_vs_1), columns(x, _coconut_where_vs_1), columns(y, _coconut_where_vs_1)))  #222 (line in Coconut source)


    def condEqualM(self, minTests: int, condition: Expr, x: Expr, y: Expr) -> bool:  #228 (line in Coconut source)
        """
        condEqualM :: Instances -> Int -> Int -> Expr -> Expr -> Expr -> Bool
        -- as condEqual, if the condition is true in enough of the tests
        """  #232 (line in Coconut source)
        return self.condEqual(condition, x, y) and sum(  #233 (line in Coconut source)
            (result is True  #234 (line in Coconut source)
            for columns in (self.few, self.more)  #235 (line in Coconut source)
            for result in columns(condition, _vars_together(condition, x, y))[0])  #236 (line in Coconut source)
            ) >= minTests  #237 (line in Coconut source)


    @_coconut_tco  #239 (line in Coconut source)
    def trueRatio(self, e: Expr) -> _Fraction:  #239 (line in Coconut source)
        """
        trueRatio :: Instances -> Int -> Expr -> Ratio Int
        -- how often a bool is True
        """  #243 (line in Coconut source)
        _coconut_where_results_0 = self.results(e)  #245 (line in Coconut source)

        return _coconut_tail_call_of(_Fraction)(sum((result is True for result in _coconut_where_results_0)), len(_coconut_where_results_0) or 1)  #244 (line in Coconut source)


    def results(self, e: Expr, vs: _coconut.typing.Optional[_coconut.typing.Sequence[Expr]]=None) -> _coconut.typing.Sequence[T.Any]:  #247 (line in Coconut source)
        """What an expression gives in every test, with variables such as its own."""  #248 (line in Coconut source)
        return [*self.few(e, (e.nubVars if vs is None else vs))[0], *self.more(e, (e.nubVars if vs is None else vs))[0]]  #249 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def isFalse(self, e: Expr) -> bool:  #251 (line in Coconut source)
        """Whether a bool isn't True in any test: it's False, or raises an error."""  #252 (line in Coconut source)
        return _coconut_tail_call_of(self._holds)(lambda columns: not any((r is True for r in columns(e, e.nubVars)[0])))  #253 (line in Coconut source)


    @_coconut_tco  #255 (line in Coconut source)
    def isTrue(self, e: Expr) -> bool:  #255 (line in Coconut source)
        """
        isTrue :: (Expr -> [Expr]) -> Expr -> Bool
        -- whether a bool is True in every test
        """  #259 (line in Coconut source)
        return _coconut_tail_call_of(self._holds)(lambda columns: all((r is True for r in columns(e, e.nubVars)[0])))  #260 (line in Coconut source)


    def isListable(self, e: Expr) -> bool:  #262 (line in Coconut source)
        return self.tiersFor(typ(e)) is not None  #262 (line in Coconut source)


    def isEq(self, e: Expr) -> bool:  #264 (line in Coconut source)
        return self.comparison("==", typ(e)) is not None  #264 (line in Coconut source)


    def isOrd(self, e: Expr) -> bool:  #266 (line in Coconut source)
        return self.comparison("<=", typ(e)) is not None  #266 (line in Coconut source)


    @_coconut_tco  #268 (line in Coconut source)
    def names(self, e: Expr) -> _coconut.typing.Iterable[str]:  #268 (line in Coconut source)
        return _coconut_tail_call_of(lookupNames)(self.instances, e)  #268 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #268 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #271 (line in Coconut source)

def _or_none(found: Maybe[_coconut_typevar_A_1]) -> _coconut.typing.Optional[_coconut_typevar_A_1]:  #271 (line in Coconut source)
    return found.x if (isinstance)(found, Just) else None  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_none)  #271 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _vars_together(*es: Expr) -> _coconut.typing.Sequence[Expr]:  #274 (line in Coconut source)
    """The variables of several expressions, sorted."""  #275 (line in Coconut source)
    if all((e.nubVars == es[0].nubVars for e in es)):  #277 (line in Coconut source)
        return es[0].nubVars  #277 (line in Coconut source)
    return _coconut_tail_call_of(tuple)(sorted(frozenset((v for e in es for v in e.nubVars)), key=((lambda _coconut_obj: _coconut_obj.key) if TYPE_CHECKING else _coconut.operator.attrgetter("key"))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_vars_together)  #274 (line in Coconut source)


def _applied(e: Expr, args: _coconut.typing.Sequence[_Column], funcs: _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]) -> _Column:  #282 (line in Coconut source)
    """
    What an expression gives in each row, from what its arguments do, and the functions in
    each row, if it isn't always the same one or takes another number of arguments.
    """  #286 (line in Coconut source)
    given = [column for column, _ in args]  #287 (line in Coconut source)
    if funcs is None and not any((bad for _, bad in args)):  #288 (line in Coconut source)
        at_once = _attempt(lambda: _as_lists(e, [*map(e.head.value, *given),]))  #289 (line in Coconut source)
        if at_once is not _raised:  #290 (line in Coconut source)
            return (at_once, False)  #291 (line in Coconut source)
    results = [  #292 (line in Coconut source)
        _raised if func is _raised or any((x is _raised for x in row))  #293 (line in Coconut source)
        else _attempt(lambda: _as_lists(e, [applyAll(func, e.head.arity, row),])[0])  #294 (line in Coconut source)
        for func, *row in zip(([e.head.value,] * len(given[0]) if funcs is None else funcs), *given)]  #295 (line in Coconut source)
    return (results, any((r is _raised for r in results)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #282 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _attempt(func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #300 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: _caught(func))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #300 (line in Coconut source)


def _caught(func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #303 (line in Coconut source)
    try:  #304 (line in Coconut source)
        return func()  #305 (line in Coconut source)
    except Exception:  #306 (line in Coconut source)
        return _raised  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #303 (line in Coconut source)


def _as_lists(e: Expr, results: T.List[T.Any]) -> T.List[T.Any]:  #310 (line in Coconut source)
    """Results that can be compared: a list for what's typed as one, such as a map or a tuple."""  #311 (line in Coconut source)
    return (  #312 (line in Coconut source)
        [r if type(r) is list else [*r,] for r in results]  #313 (line in Coconut source)
        if e.tp is not None and e.tp.tycon is list  #314 (line in Coconut source)
        else results)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_lists)  #310 (line in Coconut source)


def _all_true(compare: Expr, xs: _Column, ys: _Column) -> bool:  #319 (line in Coconut source)
    """Whether a comparison is true in each row."""  #320 (line in Coconut source)
    return not xs[1] and not ys[1] and _attempt(  #321 (line in Coconut source)
        lambda: (  #322 (line in Coconut source)
            xs[0] == ys[0] if compare.head.value is _equals  #323 (line in Coconut source)
            else all(map(compare.head.value, xs[0], ys[0])))  #324 (line in Coconut source)
        ) is True  #326 (line in Coconut source)


#: what compares values that no instance does, which lists do themselves
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_true)  #319 (line in Coconut source)


_equals: T.Any = _COMPARISONS["=="]  #330 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #330 (line in Coconut source)


def _implied(compare: Expr, conditions: _Column, xs: _Column, ys: _Column) -> bool:  #333 (line in Coconut source)
    """Whether two columns have the same in each row whose condition is true."""  #334 (line in Coconut source)
    return not conditions[1] and _attempt(  #335 (line in Coconut source)
        lambda: all(  #336 (line in Coconut source)
            (x is not _raised and y is not _raised and compare.head.value(x, y)  #337 (line in Coconut source)
            for condition, x, y in zip(conditions[0], xs[0], ys[0])  #338 (line in Coconut source)
            if condition))  #339 (line in Coconut source)
        ) is True  #341 (line in Coconut source)


# Comparing and unifying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_implied)  #333 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def indexKey(atoms: _coconut.typing.Sequence[Expr]) -> (_coconut.typing.Callable[[Expr], T.Any]):  #347 (line in Coconut source)
    """
    compareComplexityThenIndex :: [Expr] -> Expr -> Expr -> Ordering
    -- what sorts expressions by how complex they are, and then by where
    --  their constants are in a list
    """  #352 (line in Coconut source)
    places = {e: n for n, e in reversed([*enumerate(atoms),])}  #353 (line in Coconut source)
    names_key = lambda e: (  #354 (line in Coconut source)
        (1, names_key(e.func), names_key(e.arg)) if (isinstance)(e, App)  #355 (line in Coconut source)
        else e.key if e.isVar  #356 (line in Coconut source)
        else (0, True, arity(e) != 0, places.get(e, len(atoms)), e.key))  #357 (line in Coconut source)
    return _coconut_tail_call_of(memoize(2**16))(lambda e: (*complexityKey(e), names_key(e)))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexKey)  #347 (line in Coconut source)


def unrepeatedVars(e: Expr) -> bool:  #362 (line in Coconut source)
    """
    unrepeatedVars :: Expr -> Bool
    """  #365 (line in Coconut source)
    return len(vars(e)) == len(e.nubVars)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unrepeatedVars)  #362 (line in Coconut source)


if TYPE_CHECKING:  #369 (line in Coconut source)
    def unEquation(e: Expr) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Expr, Expr])]:  #369 (line in Coconut source)
        """
    unEquation :: Expr -> (Expr,Expr)
    -- the sides of an equation, or None
    """  #369 (line in Coconut source)

        if _coconut.isinstance(e, App) and _coconut.bool():  #375 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #375 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, App)  #375 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[0]  #375 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Value)  #375 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Value)(_coconut_case_item_1))[0]  #375 (line in Coconut source)
            assert _coconut_case_item_2 == "=="  #375 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_0))[1]  #375 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #375 (line in Coconut source)
            return (x, y)  #375 (line in Coconut source)
        return None  #376 (line in Coconut source)


else:  #369 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Expr, Expr])]'})  #369 (line in Coconut source)
    def unEquation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)
        """
    unEquation :: Expr -> (Expr,Expr)
    -- the sides of an equation, or None
    """  #369 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        if not _coconut_match_check_0:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #375 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, App, 'App', 2, data=False)  #375 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #375 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #375 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1[1]  #375 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #375 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, App, 'App', 2, data=False)  #375 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #375 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #375 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #375 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_4, Value if TYPE_CHECKING or _coconut_type(Value) is _coconut_type else _coconut_checkable(Value)):  #375 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Value, 'Value', 1, data=False)  #375 (line in Coconut source)
                                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == "=="):  #375 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                                            _coconut_match_check_0 = True  #375 (line in Coconut source)
            if _coconut_match_check_0:  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
                y = _coconut_match_set_name_y  #375 (line in Coconut source)

                return (x, y)  #375 (line in Coconut source)

        if not _coconut_match_check_0:  #376 (line in Coconut source)
            if _coconut_match_args_len == 1:  #376 (line in Coconut source)
                if not _coconut_match_kwargs:  #376 (line in Coconut source)
                    _coconut_match_check_0 = True  #376 (line in Coconut source)
            if _coconut_match_check_0:  #376 (line in Coconut source)

                return None  #376 (line in Coconut source)



        if _coconut_match_check_0 is False:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unEquation', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)




def isEquation(e: Expr) -> bool:  #379 (line in Coconut source)
    return unEquation(e) is not None  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEquation)  #379 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def isAssignment(e: Expr) -> bool:  #382 (line in Coconut source)
    """
    isAssignment :: Expr -> Bool
    -- whether it says what a variable equals
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(any)((side.isVar for side in ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (unEquation(e),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))(unEquation(e)))))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAssignment)  #382 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def unification(x: Expr, y: Expr) -> _coconut.typing.Optional[Bindings]:  #390 (line in Coconut source)
    """
    unification :: Expr -> Expr -> Maybe [(Expr,Expr)]
    -- what the variables in two expressions have to stand for so that
    --  they're the same, or None
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(_unified)([(x, y),], {})  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unification)  #390 (line in Coconut source)


if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _unified(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[Expr, Expr])], known: Bindings) -> _coconut.typing.Optional[Bindings]:  #399 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #401 (line in Coconut source)
        if _coconut.isinstance(pairs, _coconut.abc.Sequence) and not _coconut.isinstance(pairs, (_coconut.str, _coconut.bytes)) and _coconut.len(pairs) == 0:  #401 (line in Coconut source)
            return known  #401 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #402 (line in Coconut source)
        _coconut_case_item_3 = pairs  #402 (line in Coconut source)
        if _coconut.bool():  #402 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #402 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #402 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #402 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #402 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(_coconut_case_item_3)[1:]  #402 (line in Coconut source)
            if _coconut_case_x_0 == _coconut_case_y_0:  #402 (line in Coconut source)
                return _unified(_coconut_case_rest_0, known)  #402 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #403 (line in Coconut source)
        _coconut_case_item_5 = pairs  #403 (line in Coconut source)
        if _coconut.bool():  #403 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #403 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #403 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #403 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #403 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #403 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #403 (line in Coconut source)
            _coconut_case_y_1 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #403 (line in Coconut source)
            if _coconut_case_x_1.tp != _coconut_case_y_1.tp:  #403 (line in Coconut source)
                return None  #403 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #404 (line in Coconut source)
        _coconut_case_item_7 = pairs  #404 (line in Coconut source)
        if _coconut.bool():  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #404 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 1  #404 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #404 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #404 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #404 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #404 (line in Coconut source)
            _coconut_case_y_2 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #404 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(_coconut_case_item_7)[1:]  #404 (line in Coconut source)
            if _coconut_case_x_2.isVar:  #404 (line in Coconut source)
                return _bound(_coconut_case_x_2, _coconut_case_y_2, _coconut_case_rest_1, known)  #404 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #405 (line in Coconut source)
        _coconut_case_item_9 = pairs  #405 (line in Coconut source)
        if _coconut.bool():  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #405 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) >= 1  #405 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #405 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #405 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            _coconut_case_y_3 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #405 (line in Coconut source)
            _coconut_case_rest_2 = _coconut.list(_coconut_case_item_9)[1:]  #405 (line in Coconut source)
            if _coconut_case_y_3.isVar:  #405 (line in Coconut source)
                return _bound(_coconut_case_y_3, _coconut_case_x_3, _coconut_case_rest_2, known)  #405 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((pairs,)))  #406 (line in Coconut source)
        _coconut_case_item_11 = pairs  #406 (line in Coconut source)
        if _coconut.bool():  #406 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #406 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) >= 1  #406 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #406 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #406 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, App)  #406 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #406 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, App)  #406 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_13))[0]  #406 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_13))[1]  #406 (line in Coconut source)
            g = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_14))[0]  #406 (line in Coconut source)
            _coconut_case_y_4 = _coconut.data_fields_tuple(_coconut.fields_of(App)(_coconut_case_item_14))[1]  #406 (line in Coconut source)
            _coconut_case_rest_3 = _coconut.list(_coconut_case_item_11)[1:]  #406 (line in Coconut source)
            return _unified([(f, g), (_coconut_case_x_4, _coconut_case_y_4), *_coconut_case_rest_3], known)  #407 (line in Coconut source)
        return None  #408 (line in Coconut source)


else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('1 pairs, known', {"pairs": '_coconut.typing.Sequence[(_coconut.typing.Tuple[Expr, Expr])]', "known": 'Bindings', "return": '_coconut.typing.Optional[Bindings]'})  #399 (line in Coconut source)
    def _unified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)

        while True:  #399 (line in Coconut source)
            _coconut_match_check_1 = False  # type: _coconut.bool  #399 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

            _coconut_match_iterators_0 = _coconut_match_iterators()  #399 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #399 (line in Coconut source)
            if not _coconut_match_check_1:  #401 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #401 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #401 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #401 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #401 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 0):  #401 (line in Coconut source)
                        _coconut_match_set_name_known = _coconut_match_temp_7  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_1 = True  #401 (line in Coconut source)
                if _coconut_match_check_1:  #401 (line in Coconut source)
                    known = _coconut_match_set_name_known  #401 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #401 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #401 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #401 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([], known)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #401 (line in Coconut source)

                    return known  #401 (line in Coconut source)

            if not _coconut_match_check_1:  #402 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #402 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #402 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #402 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_8) >= 1:  #402 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_8[0]  #402 (line in Coconut source)
                            _coconut_match_set_name_known = _coconut_match_temp_9  #402 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #402 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_10[0]  #402 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_10[1]  #402 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_8[1:]  #402 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_11  #402 (line in Coconut source)
                                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                                    _coconut_match_check_1 = True  #402 (line in Coconut source)
                if _coconut_match_check_1:  #402 (line in Coconut source)
                    x = _coconut_match_set_name_x  #402 (line in Coconut source)
                    y = _coconut_match_set_name_y  #402 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #402 (line in Coconut source)
                    known = _coconut_match_set_name_known  #402 (line in Coconut source)
                    if x == y:  #402 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #402 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #402 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #402 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(x, y), *rest], known if x == y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)

                        try:  #402 (line in Coconut source)
                            _coconut_tre_check_0 = _unified is _coconut_recursive_func_0  #402 (line in Coconut source)
                        except _coconut.NameError:  #402 (line in Coconut source)
                            _coconut_tre_check_0 = False  #402 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #402 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (rest, known,), {}  #402 (line in Coconut source)
                            continue  #402 (line in Coconut source)
                        else:  #402 (line in Coconut source)
                            return _coconut_tail_call_of(_unified)(rest, known)  #402 (line in Coconut source)

                    else:  #402 (line in Coconut source)
                        _coconut_match_check_1 = False  #402 (line in Coconut source)

            if not _coconut_match_check_1:  #403 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #403 (line in Coconut source)
                if _coconut_match_args_len == 2:  #403 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #403 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #403 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_12) >= 1:  #403 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[0]  #403 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #403 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #403 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_13[1]  #403 (line in Coconut source)
                                if not _coconut_match_kwargs:  #403 (line in Coconut source)
                                    _coconut_match_check_1 = True  #403 (line in Coconut source)
                if _coconut_match_check_1:  #403 (line in Coconut source)
                    x = _coconut_match_set_name_x  #403 (line in Coconut source)
                    y = _coconut_match_set_name_y  #403 (line in Coconut source)
                    if x.tp != y.tp:  #403 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #403 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #403 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #403 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(x, y), *_], _ if x.tp != y.tp)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #403 (line in Coconut source)

                        return None  #403 (line in Coconut source)
                    else:  #403 (line in Coconut source)
                        _coconut_match_check_1 = False  #403 (line in Coconut source)

            if not _coconut_match_check_1:  #404 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #404 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #404 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #404 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_14) >= 1:  #404 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[0]  #404 (line in Coconut source)
                            _coconut_match_set_name_known = _coconut_match_temp_15  #404 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #404 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_16[0]  #404 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_16[1]  #404 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_temp_14[1:]  #404 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_17  #404 (line in Coconut source)
                                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                                    _coconut_match_check_1 = True  #404 (line in Coconut source)
                if _coconut_match_check_1:  #404 (line in Coconut source)
                    x = _coconut_match_set_name_x  #404 (line in Coconut source)
                    y = _coconut_match_set_name_y  #404 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #404 (line in Coconut source)
                    known = _coconut_match_set_name_known  #404 (line in Coconut source)
                    if x.isVar:  #404 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #404 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #404 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #404 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(x, y), *rest], known if x.isVar)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #404 (line in Coconut source)

                        return _coconut_tail_call_of(_bound)(x, y, rest, known)  #404 (line in Coconut source)
                    else:  #404 (line in Coconut source)
                        _coconut_match_check_1 = False  #404 (line in Coconut source)

            if not _coconut_match_check_1:  #405 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #405 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #405 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #405 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #405 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #405 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_18) >= 1:  #405 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[0]  #405 (line in Coconut source)
                            _coconut_match_set_name_known = _coconut_match_temp_19  #405 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #405 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_20[0]  #405 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_20[1]  #405 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut_match_temp_18[1:]  #405 (line in Coconut source)
                                _coconut_match_set_name_rest = _coconut_match_temp_21  #405 (line in Coconut source)
                                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                                    _coconut_match_check_1 = True  #405 (line in Coconut source)
                if _coconut_match_check_1:  #405 (line in Coconut source)
                    x = _coconut_match_set_name_x  #405 (line in Coconut source)
                    y = _coconut_match_set_name_y  #405 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #405 (line in Coconut source)
                    known = _coconut_match_set_name_known  #405 (line in Coconut source)
                    if y.isVar:  #405 (line in Coconut source)
                        if _coconut_match_iterators_0 and not TYPE_CHECKING:  #405 (line in Coconut source)
                            _coconut_match_iterators_0.clear()  #405 (line in Coconut source)
                        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #405 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(x, y), *rest], known if y.isVar)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #405 (line in Coconut source)

                        return _coconut_tail_call_of(_bound)(y, x, rest, known)  #405 (line in Coconut source)
                    else:  #405 (line in Coconut source)
                        _coconut_match_check_1 = False  #405 (line in Coconut source)

            if not _coconut_match_check_1:  #406 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #406 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #406 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #406 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_22) >= 1:  #406 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_22[0]  #406 (line in Coconut source)
                            _coconut_match_set_name_known = _coconut_match_temp_23  #406 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #406 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_temp_24[0]  #406 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_24[1]  #406 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut_match_temp_22[1:]  #406 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_25, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))) and (_coconut.isinstance(_coconut_match_temp_26, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #406 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_25, App, 'App', 2, data=False)  #406 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_26, App, 'App', 2, data=False)  #406 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_27  #406 (line in Coconut source)
                                    if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_29 is not None):  #406 (line in Coconut source)
                                        _coconut_match_set_name_f = _coconut_match_temp_28[0]  #406 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_28[1]  #406 (line in Coconut source)
                                        _coconut_match_set_name_g = _coconut_match_temp_29[0]  #406 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_29[1]  #406 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                            _coconut_match_check_1 = True  #406 (line in Coconut source)
                if _coconut_match_check_1:  #406 (line in Coconut source)
                    f = _coconut_match_set_name_f  #406 (line in Coconut source)
                    x = _coconut_match_set_name_x  #406 (line in Coconut source)
                    g = _coconut_match_set_name_g  #406 (line in Coconut source)
                    y = _coconut_match_set_name_y  #406 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #406 (line in Coconut source)
                    known = _coconut_match_set_name_known  #406 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #406 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #406 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #406 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(class App(f, x), class App(g, y)), *rest], known)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #406 (line in Coconut source)

                    try:  #407 (line in Coconut source)
                        _coconut_tre_check_0 = _unified is _coconut_recursive_func_0  #407 (line in Coconut source)
                    except _coconut.NameError:  #407 (line in Coconut source)
                        _coconut_tre_check_0 = False  #407 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #407 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = ([(f, g), (x, y), *rest], known,), {}  #407 (line in Coconut source)
                        continue  #407 (line in Coconut source)
                    else:  #407 (line in Coconut source)
                        return _coconut_tail_call_of(_unified)([(f, g), (x, y), *rest], known)  #407 (line in Coconut source)


            if not _coconut_match_check_1:  #408 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
                if _coconut_match_args_len == 2:  #408 (line in Coconut source)
                    if not _coconut_match_kwargs:  #408 (line in Coconut source)
                        _coconut_match_check_1 = True  #408 (line in Coconut source)
                if _coconut_match_check_1:  #408 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #408 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #408 (line in Coconut source)

                    return None  #408 (line in Coconut source)



            if _coconut_match_check_1 is False:  #399 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _unified', _coconut_match_args, _coconut_match_kwargs)  #399 (line in Coconut source)
            return None  #399 (line in Coconut source)

    _coconut_recursive_func_0 = _unified  #399 (line in Coconut source)



@_coconut_tco  #411 (line in Coconut source)
def _bound(v: Expr, e: Expr, rest: _coconut.typing.Sequence[(_coconut.typing.Tuple[Expr, Expr])], known: Bindings) -> _coconut.typing.Optional[Bindings]:  #411 (line in Coconut source)
    _coconut_where_new_0 = {v: e}  #421 (line in Coconut source)


    if v in e.nubVars:  #412 (line in Coconut source)
        return None  #411 (line in Coconut source)
    return _coconut_tail_call_of(_unified)(  #413 (line in Coconut source)
            [(substituteValues(x, _coconut_where_new_0), substituteValues(y, _coconut_where_new_0)) for x, y in rest], {  #414 (line in Coconut source)
                **{other: substituteValues(found, _coconut_where_new_0) for other, found in known.items()},  #416 (line in Coconut source)
                **_coconut_where_new_0})  #417 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bound)  #411 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def unify(x: Expr, y: Expr) -> Maybe[Expr]:  #424 (line in Coconut source)
    """
    unify :: Expr -> Expr -> Maybe Expr
    """  #427 (line in Coconut source)
    if (found := unification(x, y)) is None:  #428 (line in Coconut source)
        return nothing  #428 (line in Coconut source)
    return _coconut_tail_call_of(Just)(substituteValues(x, found))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unify)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def hasCanonInstanceOf(e: Expr, pattern: Expr) -> bool:  #431 (line in Coconut source)
    """
    hasCanonInstanceOf :: Expr -> Expr -> Bool
    -- whether something in an expression has the form of a pattern, and its
    --  variables are in the same order
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(any)((_is_canon_instance(sub, pattern) for sub in subexprs(e)))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasCanonInstanceOf)  #431 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _is_canon_instance(e: Expr, pattern: Expr) -> bool:  #440 (line in Coconut source)
    _coconut_where_found_1 = matching(e, pattern)  #445 (line in Coconut source)
    _coconut_where_stand_for_0 = [  #446 (line in Coconut source)
        x for _, x in sorted((({} if _coconut_where_found_1 is None else _coconut_where_found_1)).items(), key=(lambda pair: exprKey(pair[0])))]  #447 (line in Coconut source)


    if not (_coconut_where_found_1 is not None):  #441 (line in Coconut source)
        return False  #441 (line in Coconut source)
    return _coconut_tail_call_of(all)(  #441 (line in Coconut source)
            (exprKey(x) < exprKey(y) for x, y in zip(_coconut_where_stand_for_0, _coconut_where_stand_for_0[1:])))  #442 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_canon_instance)  #440 (line in Coconut source)


__all__ = [  #451 (line in Coconut source)
    "hasCanonInstanceOf",  #452 (line in Coconut source)
    "indexKey",  #453 (line in Coconut source)
    "isAssignment",  #454 (line in Coconut source)
    "isEquation",  #455 (line in Coconut source)
    "lookupTiers",  #456 (line in Coconut source)
    "mkListable",  #457 (line in Coconut source)
    "reifyInstances",  #458 (line in Coconut source)
    "reifyListable",  #459 (line in Coconut source)
    "Testing",  #460 (line in Coconut source)
    "unEquation",  #461 (line in Coconut source)
    "unification",  #462 (line in Coconut source)
    "unify",  #463 (line in Coconut source)
    "unrepeatedVars"]  #464 (line in Coconut source)
__all__.extend(_Express.__all__)  # NOQA (re-exported; pyright reads this form)  #466 (line in Coconut source)
