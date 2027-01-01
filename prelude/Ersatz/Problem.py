#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3695dc62

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Ersatz/Problem.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Problem: the state that a problem is built up in, and the formats that
other solvers read it in.

A problem is an action in a monad with a state that has a SAT in it, usually a
State[SAT, A] or a StateT over IO. For problems with universally quantified
variables (forall_), the state is a QSAT. Another type of state can have a SAT
inside of it by defining

    __sat__, a method that gives the SAT
    __putSat__, a method that gives a copy of the state with another SAT

(and __qsat__ and __putQsat__, if it has a QSAT).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base import inttree  #18 (line in Coconut source)
from prelude.base.classes import bind  #19 (line in Coconut source)
from prelude.base.classes import pure  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.instances import noInstance  #21 (line in Coconut source)
from prelude.base.show import showParen  #22 (line in Coconut source)
from prelude.base.show import showsPrec  #22 (line in Coconut source)
from prelude.base.show import showString  #22 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #24 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #25 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #26 (line in Coconut source)
from prelude.Control.Monad.State import runState  #27 (line in Coconut source)
from prelude.Control.Monad.State import State  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #28 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #29 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import Formula  #30 (line in Coconut source)
from prelude.Ersatz.Internal.Formula import formulaLiteral  #30 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import Literal  #31 (line in Coconut source)
from prelude.Ersatz.Internal.Literal import literalTrue  #31 (line in Coconut source)


#: a clause, as the numbers of its literals
if TYPE_CHECKING:  #35 (line in Coconut source)
    _Ints = _coconut.TypeAliasType("_Ints", 'T.FrozenSet[int]')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _Ints = _coconut_type_alias('_Ints', 'T.FrozenSet[int]', _coconut.globals())  #35 (line in Coconut source)



class SAT(_coconut.NamedTuple("SAT", [("lastAtom", 'int'), ("formula", 'Formula'), ("stableMap", 'T.Any')])):  #38 (line in Coconut source)
    """
    data SAT = SAT { _lastAtom :: Int, _formula :: Formula, _stableMap :: HashMap (StableName ()) Literal }
    -- the number of the last variable, the clauses so far, and the literals that have been
    -- made equal to parts of them (a map of prelude.base.inttree's from objects' ids to a
    -- literal and the object, which can't go away as long as it's here)
    """  #48 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('lastAtom', 'formula', 'stableMap')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        lastAtom: int  #38 (line in Coconut source)
        formula: Formula  #38 (line in Coconut source)
        stableMap: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lastAtom, formula, stableMap,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls,  #38 (line in Coconut source)
        lastAtom: int=1,  #39 (line in Coconut source)
        formula: Formula=formulaLiteral(literalTrue),  #40 (line in Coconut source)
        stableMap: T.Any=None):  #41 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (lastAtom, formula, stableMap))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #38 (line in Coconut source)
        _field_defaults = {"lastAtom": __new__.__defaults__[0], "formula": __new__.__defaults__[1], "stableMap": __new__.__defaults__[2]}  #38 (line in Coconut source)

    @staticmethod  #50 (line in Coconut source)
    def __def__() -> SAT:  #51 (line in Coconut source)
        return SAT()  #51 (line in Coconut source)


    def __sat__(self) -> SAT:  #53 (line in Coconut source)
        return self  #53 (line in Coconut source)

    def __putSat__(self, new: SAT) -> SAT:  #54 (line in Coconut source)
        return new  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(  #56 (line in Coconut source)
            d > 10, (  #57 (line in Coconut source)
                _coconut_base_compose(showString(" mempty"),  #63 (line in Coconut source)
                (showsPrec(11, self.formula), 0, False),  #62 (line in Coconut source)
                (showString(" "), 0, False),  #61 (line in Coconut source)
                (showsPrec(11, self.lastAtom), 0, False),  #60 (line in Coconut source)
                (showString("SAT "), 0, False))))  #59 (line in Coconut source)


    def __dimacsNumVariables__(self) -> int:  #67 (line in Coconut source)
        return self.lastAtom  #67 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def __dimacsClauses__(self) -> _coconut.typing.Sequence[_Ints]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(_sat_clauses)(self)  #68 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lastAtom', 'formula', 'stableMap'))  #68 (line in Coconut source)

class QSAT(_coconut.NamedTuple("QSAT", [("universals", '_Ints'), ("qsatSat", 'SAT')])):  #71 (line in Coconut source)
    """
    data QSAT = QSAT { _universals :: IntSet, _qsatSat :: SAT }
    -- a SAT of which some variables are universally quantified: each of those is after all of
    -- the variables that were made before it, which can't depend on it
    """  #76 (line in Coconut source)

    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('universals', 'qsatSat')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        universals: _Ints  #71 (line in Coconut source)
        qsatSat: SAT  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (universals, qsatSat,) = _coconut.data_field_getters(2)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    def __new__(cls, universals: _Ints=frozenset(), qsatSat: SAT=SAT()):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (universals, qsatSat))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #71 (line in Coconut source)
        _field_defaults = {"universals": __new__.__defaults__[0], "qsatSat": __new__.__defaults__[1]}  #71 (line in Coconut source)

    @staticmethod  #78 (line in Coconut source)
    def __def__() -> QSAT:  #79 (line in Coconut source)
        return QSAT()  #79 (line in Coconut source)


    def __sat__(self) -> SAT:  #81 (line in Coconut source)
        return self.qsatSat  #81 (line in Coconut source)

    def __putSat__(self, new: SAT) -> QSAT:  #82 (line in Coconut source)
        return QSAT(self.universals, new)  #82 (line in Coconut source)

    def __qsat__(self) -> QSAT:  #83 (line in Coconut source)
        return self  #83 (line in Coconut source)

    def __putQsat__(self, new: QSAT) -> QSAT:  #84 (line in Coconut source)
        return new  #84 (line in Coconut source)


    def __qdimacsNumVariables__(self) -> int:  #86 (line in Coconut source)
        # (the innermost quantifier has to be an existential one)
        return self.qsatSat.lastAtom + int(self.qsatSat.lastAtom in self.universals)  #88 (line in Coconut source)


    def __qdimacsQuantified__(self) -> _coconut.typing.Sequence[Quant]:  #90 (line in Coconut source)
        _coconut_where_first_0 = min(self.universals, default=self.__qdimacsNumVariables__() + 1)  #95 (line in Coconut source)

        return [  #91 (line in Coconut source)
            (Forall if atom in self.universals else Exists)(atom)  #92 (line in Coconut source)
            for atom in range(_coconut_where_first_0, self.__qdimacsNumVariables__() + 1)]  #93 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __qdimacsClauses__(self) -> _coconut.typing.Sequence[_Ints]:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_sat_clauses)(self.qsatSat)  #97 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('universals', 'qsatSat'))  #97 (line in Coconut source)

class _coconut_union_Quant(_coconut.union_base):  #100 (line in Coconut source)
    """
    data Quant = Exists { getQuant :: Int } | Forall { getQuant :: Int }
    """  #103 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Exists], _coconut.typing.Type[Forall]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quant]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('Exists', 'Forall')  #100 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Quant = _coconut.class_named(_coconut_py_str('Quant'))(_coconut_union_Quant)  #100 (line in Coconut source)
class Exists(_coconut_union_Quant, _coconut.NamedTuple("Exists", [("getQuant", 'int')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('getQuant',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        getQuant: int  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getQuant,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getQuant',))  #104 (line in Coconut source)
class Forall(_coconut_union_Quant, _coconut.NamedTuple("Forall", [("getQuant", 'int')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('getQuant',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        getQuant: int  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getQuant,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getQuant',))  #105 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    Quant: _coconut.typing.TypeAlias = Exists | Forall  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_Quant.__union_variants__ = (Exists, Forall)  #100 (line in Coconut source)
    _coconut_union_Quant.__union__ = _coconut_union_Quant  #100 (line in Coconut source)
    Quant = _coconut_union_Quant  #100 (line in Coconut source)

def _sat_clauses(s: SAT) -> _coconut.typing.Sequence[_Ints]:  #108 (line in Coconut source)
    return [clause.clauseSet for clause in s.formula.formulaSet]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sat_clauses)  #108 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _sat_of(s: T.Any) -> SAT:  #113 (line in Coconut source)
    if (defines)(s, "__sat__"):  #114 (line in Coconut source)
        return _coconut_tail_call_of(method(s, "__sat__"))()  #114 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasSAT", s)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sat_of)  #113 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _qsat_of(s: T.Any) -> QSAT:  #117 (line in Coconut source)
    if (defines)(s, "__qsat__"):  #118 (line in Coconut source)
        return _coconut_tail_call_of(method(s, "__qsat__"))()  #118 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("HasQSAT", s)  #118 (line in Coconut source)


# The lenses of the state's parts: use(lastAtom), formula %= f, …

#: sat :: HasSAT s => Lens' s SAT
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_qsat_of)  #117 (line in Coconut source)


sat: Lens = lens(_sat_of, lambda s, new: method(s, "__putSat__")(new))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _part(name: str) -> Lens:  #127 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_base_compose(  #127 (line in Coconut source)
        _sat_of, (_coconut_complex_partial(getattr, {1: name}, 2, ()), 0, False)),  #128 (line in Coconut source)
        lambda s, new: method(s, "__putSat__")(_sat_of(s)._replace(**{name: new})))  #129 (line in Coconut source)


#: lastAtom :: HasSAT s => Lens' s Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #127 (line in Coconut source)


lastAtom: Lens = _part("lastAtom")  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#: formula :: HasSAT s => Lens' s Formula
formula: Lens = _part("formula")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)

#: stableMap :: HasSAT s => Lens' s (HashMap (StableName ()) Literal)
stableMap: Lens = _part("stableMap")  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)

#: qsat :: HasQSAT s => Lens' s QSAT
qsat: Lens = lens(_qsat_of, lambda s, new: method(s, "__putQsat__")(new))  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)

#: universals :: HasQSAT s => Lens' s IntSet
universals: Lens = lens(  #146 (line in Coconut source)
    _coconut_base_compose(_qsat_of, (((lambda _coconut_obj: _coconut_obj.universals) if TYPE_CHECKING else _coconut.operator.attrgetter("universals")), 0, False)),  #147 (line in Coconut source)
    lambda s, new: method(s, "__putQsat__")(_qsat_of(s)._replace(universals=new)))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #152 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def withSAT(func: _coconut.typing.Callable[[SAT], (_coconut.typing.Tuple[_coconut_typevar_A_0, SAT])]) -> State[T.Any, _coconut_typevar_A_0]:  #152 (line in Coconut source)
    """
    An action from a function of the SAT, in any monad whose state has one.
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(State)(_coconut_partial(_through, func))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSAT)  #152 (line in Coconut source)


def _through(func: _coconut.typing.Callable[[SAT], (_coconut.typing.Tuple[T.Any, SAT])], s: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #159 (line in Coconut source)
    _coconut_where_result_0, _coconut_where_new_0 = func(_sat_of(s))  #161 (line in Coconut source)


    return (_coconut_where_result_0, method(s, "__putSat__")(_coconut_where_new_0))  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def runSAT(m: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    runSAT :: StateT SAT m a -> m (a, SAT)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(m, SAT())  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSAT)  #164 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #174 (line in Coconut source)
def runSAT_(m: State[SAT, _coconut_typevar_A_1]) -> (_coconut.typing.Tuple[_coconut_typevar_A_1, SAT]):  #171 (line in Coconut source)
    """
    runSAT' :: StateT SAT Identity a -> (a, SAT)
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(runState)(m, SAT())  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSAT_)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def runQSAT(m: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    runQSAT :: StateT QSAT m a -> m (a, QSAT)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(m, QSAT())  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runQSAT)  #178 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def runQSAT_(m: State[QSAT, _coconut_typevar_A_2]) -> (_coconut.typing.Tuple[_coconut_typevar_A_2, QSAT]):  #185 (line in Coconut source)
    """
    runQSAT' :: StateT QSAT Identity a -> (a, QSAT)
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(runState)(m, QSAT())  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runQSAT_)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def dimacsSAT(m: State[SAT, T.Any]) -> bytes:  #192 (line in Coconut source)
    """
    dimacsSAT :: StateT SAT Identity a -> Lazy.ByteString
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(dimacs)(runSAT_(m)[1])  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimacsSAT)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def qdimacsQSAT(m: State[QSAT, T.Any]) -> bytes:  #199 (line in Coconut source)
    """
    qdimacsQSAT :: StateT QSAT Identity a -> Lazy.ByteString
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(qdimacs)(runQSAT_(m)[1])  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qdimacsQSAT)  #199 (line in Coconut source)


def newLiteral(s: SAT) -> (_coconut.typing.Tuple[Literal, SAT]):  #206 (line in Coconut source)
    """A new variable, and the SAT with it."""  #207 (line in Coconut source)
    _coconut_where_atom_0 = s.lastAtom + 1  #209 (line in Coconut source)


    # literalExists :: MonadSAT s m => m Literal
    return (Literal(_coconut_where_atom_0), SAT(_coconut_where_atom_0, s.formula, s.stableMap))  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newLiteral)  #206 (line in Coconut source)


literalExists: State[T.Any, Literal] = withSAT(newLiteral)  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


def _new_universal(s: T.Any) -> (_coconut.typing.Tuple[Literal, T.Any]):  #216 (line in Coconut source)
    _coconut_where_q_0 = _qsat_of(s)  #218 (line in Coconut source)
    _coconut_where_literal_0, _coconut_where_inner_0 = newLiteral(_coconut_where_q_0.qsatSat)  #219 (line in Coconut source)
    _coconut_where_new_1 = QSAT(_coconut_where_q_0.universals | {_coconut_where_literal_0.literalId}, _coconut_where_inner_0)  #220 (line in Coconut source)


    # literalForall :: MonadQSAT s m => m Literal
    return (_coconut_where_literal_0, method(s, "__putQsat__")(_coconut_where_new_1))  #217 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_universal)  #216 (line in Coconut source)


literalForall: State[T.Any, Literal] = State(_new_universal)  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def assertFormula(clauses: Formula) -> State[T.Any, Unit]:  #227 (line in Coconut source)
    """
    assertFormula :: MonadSAT s m => Formula -> m ()
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(withSAT)(lambda s: ((), s._replace(formula=s.formula.__mappend__(clauses))))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertFormula)  #227 (line in Coconut source)


def namedLiteral(x: T.Any, s: SAT) -> _coconut.typing.Optional[Literal]:  #234 (line in Coconut source)
    """The literal that generateLiteral made for this very object, if it has."""  #235 (line in Coconut source)
    _coconut_where_found_0 = inttree.lookup(id(x), s.stableMap)  #237 (line in Coconut source)


    return _coconut_where_found_0[0] if _coconut_where_found_0 is not None else None  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedLiteral)  #234 (line in Coconut source)


def nameLiteral(x: T.Any, literal: Literal, s: SAT) -> SAT:  #240 (line in Coconut source)
    """Remember an object's literal."""  #241 (line in Coconut source)
    return SAT(s.lastAtom, s.formula, inttree.insert(id(x), (literal, x), s.stableMap))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameLiteral)  #240 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def generateLiteral(x: T.Any, func: _coconut.typing.Callable[[Literal], T.Any]) -> T.Any:  #245 (line in Coconut source)
    """
    generateLiteral :: MonadSAT s m => a -> (Literal -> m ()) -> m Literal
    -- the literal that was made for this very object (rather than an equal one), or else a
    -- new one, which is first given to an action that says what it is
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withSAT(_coconut_partial(_generated, x)),  #251 (line in Coconut source)
        (lambda found: pure(found[1]) if found[0] else _defining(func, found[1])))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateLiteral)  #245 (line in Coconut source)


def _generated(x: T.Any, s: SAT) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[bool, Literal]), SAT]):  #256 (line in Coconut source)
    known = namedLiteral(x, s)  #257 (line in Coconut source)
    if known is not None:  #258 (line in Coconut source)
        return ((True, known), s)  #259 (line in Coconut source)
    literal, new = newLiteral(s)  #260 (line in Coconut source)
    return ((False, literal), nameLiteral(x, literal, new))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_generated)  #256 (line in Coconut source)


@do  #264 (line in Coconut source)
@_coconut_lazy_annotated  #265 (line in Coconut source)
async def _defining(func: _coconut.typing.Callable[[Literal], T.Any], literal: Literal) -> T.Any:  #265 (line in Coconut source)
    await func(literal)  #266 (line in Coconut source)
    return pure(literal)  #267 (line in Coconut source)


# Printing problems for solvers:



def _line(*parts: T.Any) -> str:  #273 (line in Coconut source)
    return " ".join(_coconut.map(str, parts)) + "\n"  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #273 (line in Coconut source)


def _header(comments: _coconut.typing.Sequence[str], *problem: T.Any) -> str:  #276 (line in Coconut source)
    return ("".join([_line("c", comment) for comment in comments]) + _line("p", *problem))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header)  #276 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _clause(clause: _Ints) -> str:  #281 (line in Coconut source)
    return _coconut_tail_call_of(_line)(*sorted(clause, reverse=True), 0)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clause)  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _comments(problem: T.Any, name: str) -> _coconut.typing.Sequence[str]:  #284 (line in Coconut source)
    if (defines)(problem, name):  #285 (line in Coconut source)
        return _coconut_tail_call_of(method(problem, name))()  #285 (line in Coconut source)
    return []  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comments)  #284 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def dimacs(problem: T.Any) -> bytes:  #288 (line in Coconut source)
    """
    dimacs :: DIMACS t => t -> Builder
    -- a problem in the format of the DIMACS challenge, which every solver reads. A DIMACS is
    -- a type with __dimacsNumVariables__ and __dimacsClauses__ methods, which give the last
    -- variable's number and the clauses as sets of ints, and a __dimacsComments__ method if
    -- there are any
    """  #295 (line in Coconut source)
    _coconut_where_variables_0 = method(problem, "__dimacsNumVariables__")()  #300 (line in Coconut source)
    _coconut_where_clauses_0 = method(problem, "__dimacsClauses__")()  #301 (line in Coconut source)


    return _coconut_tail_call_of((  #296 (line in Coconut source)
        _header(_comments(problem, "__dimacsComments__"), "cnf", _coconut_where_variables_0, len(_coconut_where_clauses_0))  #297 (line in Coconut source)
        + "".join(map(_clause, _coconut_where_clauses_0))  #298 (line in Coconut source)
        ).encode)()  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimacs)  #288 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def qdimacs(problem: T.Any) -> bytes:  #304 (line in Coconut source)
    """
    qdimacs :: QDIMACS t => t -> Builder
    -- a problem with quantifiers. A QDIMACS has the methods of a DIMACS, with a q before
    -- their names (__qdimacsClauses__), and __qdimacsQuantified__, which gives Quants from the
    -- outermost one
    """  #310 (line in Coconut source)
    _coconut_where_variables_1 = method(problem, "__qdimacsNumVariables__")()  #323 (line in Coconut source)
    _coconut_where_clauses_1 = method(problem, "__qdimacsClauses__")()  #324 (line in Coconut source)


    return _coconut_tail_call_of((  #311 (line in Coconut source)
        _header(  #312 (line in Coconut source)
            _comments(problem, "__qdimacsComments__"), "cnf", _coconut_where_variables_1, len(_coconut_where_clauses_1))  #313 (line in Coconut source)
        + "".join(  #315 (line in Coconut source)
            [_line(  #316 (line in Coconut source)
                "a" if (_coconut.isinstance)(quants[0], Forall) else "e", *map(((lambda _coconut_obj: _coconut_obj.getQuant) if TYPE_CHECKING else _coconut.operator.attrgetter("getQuant")), quants), 0)  #317 (line in Coconut source)
            for quants in _runs(method(problem, "__qdimacsQuantified__")())])  #319 (line in Coconut source)
        + "".join(map(_clause, _coconut_where_clauses_1))  #321 (line in Coconut source)
        ).encode)()  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(qdimacs)  #304 (line in Coconut source)


def _runs(quants: _coconut.typing.Sequence[Quant]) -> T.List[T.List[Quant]]:  #327 (line in Coconut source)
    return reduce(_add_quant, quants, [])  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_runs)  #327 (line in Coconut source)


def _add_quant(runs: T.List[T.List[Quant]], quant: Quant) -> T.List[T.List[Quant]]:  #330 (line in Coconut source)
    if runs and type(runs[-1][-1]) is type(quant):  #331 (line in Coconut source)
        runs[-1].append(quant)  #332 (line in Coconut source)
    else:  #333 (line in Coconut source)
        runs.append([quant,])  # NOQA (a local list)  #334 (line in Coconut source)
    return runs  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_quant)  #330 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def wdimacs(problem: T.Any) -> bytes:  #338 (line in Coconut source)
    """
    wdimacs :: WDIMACS t => t -> Builder
    -- a problem of satisfying clauses with as much weight as possible. A WDIMACS has the
    -- methods of a DIMACS, with a w before their names, and __wdimacsTopWeight__, the weight of
    -- a clause that has to be satisfied; its clauses are pairs of a weight and a set
    """  #344 (line in Coconut source)
    _coconut_where_clauses_2 = method(problem, "__wdimacsClauses__")()  #354 (line in Coconut source)


    return _coconut_tail_call_of((  #345 (line in Coconut source)
        _header(  #346 (line in Coconut source)
            _comments(problem, "__wdimacsComments__"),  #347 (line in Coconut source)
            "wcnf",  #348 (line in Coconut source)
            method(problem, "__wdimacsNumVariables__")(),  #349 (line in Coconut source)
            len(_coconut_where_clauses_2),  #350 (line in Coconut source)
            method(problem, "__wdimacsTopWeight__")()  #351 (line in Coconut source)
        ) + "".join([_line(weight, *sorted(clause), 0) for weight, clause in _coconut_where_clauses_2])  #352 (line in Coconut source)
        ).encode)()  #353 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(wdimacs)  #338 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def writeDimacs_(path: str, problem: T.Any) -> T.Any:  #357 (line in Coconut source)
    """
    writeDimacs' :: (MonadIO m, DIMACS t) => FilePath -> t -> m ()
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of((liftIO))(writeFile(path, dimacs(problem)))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDimacs_)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def writeQdimacs_(path: str, problem: T.Any) -> T.Any:  #364 (line in Coconut source)
    """
    writeQdimacs' :: (MonadIO m, QDIMACS t) => FilePath -> t -> m ()
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of((liftIO))(writeFile(path, qdimacs(problem)))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeQdimacs_)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def writeWdimacs_(path: str, problem: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    writeWdimacs' :: (MonadIO m, WDIMACS t) => FilePath -> t -> m ()
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of((liftIO))(writeFile(path, wdimacs(problem)))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeWdimacs_)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def writeDimacs(path: str, m: T.Any) -> T.Any:  #378 (line in Coconut source)
    """
    writeDimacs :: (MonadIO m, DIMACS s, Default s) => FilePath -> StateT s m a -> m ()
    -- of a problem whose state is a SAT
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runSAT(m), (lambda result: writeDimacs_(path, result[1])))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeDimacs)  #378 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def writeQdimacs(path: str, m: T.Any) -> T.Any:  #386 (line in Coconut source)
    """
    writeQdimacs :: (MonadIO m, QDIMACS s, Default s) => FilePath -> StateT s m a -> m ()
    -- of a problem whose state is a QSAT
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runQSAT(m), (lambda result: writeQdimacs_(path, result[1])))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeQdimacs)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def writeWdimacs(path: str, start: T.Any, m: T.Any) -> T.Any:  #394 (line in Coconut source)
    """
    writeWdimacs :: (MonadIO m, WDIMACS s, Default s) => FilePath -> StateT s m a -> m ()
    -- of a problem whose state is a WDIMACS, given the one to start with
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runStateT(m, start), (lambda result: writeWdimacs_(path, result[1])))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeWdimacs)  #394 (line in Coconut source)


__all__ = [  #402 (line in Coconut source)
    "SAT",  #403 (line in Coconut source)
    "QSAT",  #404 (line in Coconut source)
    "Quant",  #405 (line in Coconut source)
    "Exists",  #406 (line in Coconut source)
    "Forall",  #407 (line in Coconut source)
    "sat",  #408 (line in Coconut source)
    "lastAtom",  #409 (line in Coconut source)
    "formula",  #410 (line in Coconut source)
    "stableMap",  #411 (line in Coconut source)
    "qsat",  #412 (line in Coconut source)
    "universals",  #413 (line in Coconut source)
    "withSAT",  #414 (line in Coconut source)
    "runSAT",  #415 (line in Coconut source)
    "runSAT_",  #416 (line in Coconut source)
    "runQSAT",  #417 (line in Coconut source)
    "runQSAT_",  #418 (line in Coconut source)
    "dimacsSAT",  #419 (line in Coconut source)
    "qdimacsQSAT",  #420 (line in Coconut source)
    "newLiteral",  #421 (line in Coconut source)
    "literalExists",  #422 (line in Coconut source)
    "literalForall",  #423 (line in Coconut source)
    "assertFormula",  #424 (line in Coconut source)
    "namedLiteral",  #425 (line in Coconut source)
    "nameLiteral",  #426 (line in Coconut source)
    "generateLiteral",  #427 (line in Coconut source)
    "dimacs",  #428 (line in Coconut source)
    "qdimacs",  #429 (line in Coconut source)
    "wdimacs",  #430 (line in Coconut source)
    "writeDimacs",  #431 (line in Coconut source)
    "writeDimacs_",  #432 (line in Coconut source)
    "writeQdimacs",  #433 (line in Coconut source)
    "writeQdimacs_",  #434 (line in Coconut source)
    "writeWdimacs",  #435 (line in Coconut source)
    "writeWdimacs_"]  #436 (line in Coconut source)
