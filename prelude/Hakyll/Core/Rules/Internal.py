#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6facc6b7

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Hakyll/Core/Rules/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Rules.Internal (the hakyll package): what rules come to.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.Control.Monad import mapM  #11 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import asks  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #13 (line in Coconut source)
from prelude.Data.Set import Set  #14 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #15 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #16 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Everything  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import filterMatches  #17 (line in Coconut source)
from prelude.Hakyll.Core.Identifier.Pattern import Pattern  #17 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #22 (line in Coconut source)
from prelude.Hakyll.Core.Metadata import Metadata  #23 (line in Coconut source)
from prelude.Hakyll.Core.Provider import Provider  #24 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceList  #24 (line in Coconut source)
from prelude.Hakyll.Core.Provider import resourceMetadata  #24 (line in Coconut source)
from prelude.Hakyll.Core.Routes import Routes  #25 (line in Coconut source)


class RulesRead(_coconut.NamedTuple("RulesRead", [("rulesProvider", 'Provider'), ("rulesMatches", '_coconut.typing.Sequence[Identifier]'), ("rulesVersion", 'Maybe[str]')])):  #28 (line in Coconut source)
    """
    data RulesRead = RulesRead {
        rulesProvider :: Provider,
        rulesMatches :: [Identifier],  -- which items the rules are for
        rulesVersion :: Maybe String
    }
    """  #39 (line in Coconut source)


    #: How to make each item
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('rulesProvider', 'rulesMatches', 'rulesVersion')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        rulesProvider: Provider  #28 (line in Coconut source)
        rulesMatches: _coconut.typing.Sequence[Identifier]  #28 (line in Coconut source)
        rulesVersion: Maybe[str]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rulesProvider, rulesMatches, rulesVersion,) = _coconut.data_field_getters(3)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rulesProvider', 'rulesMatches', 'rulesVersion'))  #28 (line in Coconut source)

if TYPE_CHECKING:  #43 (line in Coconut source)
    Compilers = _coconut.TypeAliasType("Compilers", 'T.Tuple[(_coconut.typing.Tuple[Identifier, Compiler[Item[T.Any]]]), ...]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    Compilers = _coconut_type_alias('Compilers', 'T.Tuple[(_coconut.typing.Tuple[Identifier, Compiler[Item[T.Any]]]), ...]', _coconut.globals())  #43 (line in Coconut source)



class RuleSet(_coconut.NamedTuple("RuleSet", [("rulesRoutes", 'Routes'), ("rulesCompilers", 'Compilers'), ("rulesResources", 'Set[Identifier]'), ("rulesPattern", 'Pattern')])):  #46 (line in Coconut source)
    """
    data RuleSet = RuleSet {
        rulesRoutes :: Routes,
        rulesCompilers :: [(Identifier, Compiler SomeItem)],
        rulesResources :: Set Identifier,  -- the files that are used
        rulesPattern :: Pattern  -- what the names of files that would be are like
    }
    """  #59 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('rulesRoutes', 'rulesCompilers', 'rulesResources', 'rulesPattern')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        rulesRoutes: Routes  #46 (line in Coconut source)
        rulesCompilers: Compilers  #46 (line in Coconut source)
        rulesResources: Set[Identifier]  #46 (line in Coconut source)
        rulesPattern: Pattern  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rulesRoutes, rulesCompilers, rulesResources, rulesPattern,) = _coconut.data_field_getters(4)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    def __new__(cls,  #46 (line in Coconut source)
        rulesRoutes: Routes=Routes(()),  #47 (line in Coconut source)
        rulesCompilers: Compilers=(),  #48 (line in Coconut source)
        rulesResources: Set[Identifier]=frozenset(),  #49 (line in Coconut source)
        rulesPattern: Pattern=Everything()):  #50 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rulesRoutes, rulesCompilers, rulesResources, rulesPattern))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #46 (line in Coconut source)
        _field_defaults = {"rulesRoutes": __new__.__defaults__[0], "rulesCompilers": __new__.__defaults__[1], "rulesResources": __new__.__defaults__[2], "rulesPattern": __new__.__defaults__[3]}  #46 (line in Coconut source)

    def __mappend__(self, other: RuleSet) -> RuleSet:  #61 (line in Coconut source)
        return RuleSet(  #61 (line in Coconut source)
            self.rulesRoutes.__mappend__(other.rulesRoutes),  #62 (line in Coconut source)
            (*self.rulesCompilers, *other.rulesCompilers),  #63 (line in Coconut source)
            self.rulesResources | other.rulesResources,  #64 (line in Coconut source)
            _either(self.rulesPattern, other.rulesPattern))  #65 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __mempty__() -> RuleSet:  #69 (line in Coconut source)
        return RuleSet()  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rulesRoutes', 'rulesCompilers', 'rulesResources', 'rulesPattern'))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _either(x: Pattern, y: Pattern) -> Pattern:  #72 (line in Coconut source)
    if (isinstance)(x, Everything) or (isinstance)(y, Everything):  #73 (line in Coconut source)
        return _coconut_tail_call_of(Everything)()  #73 (line in Coconut source)
    return x | y  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_either)  #72 (line in Coconut source)


class RulesState(_coconut.NamedTuple("RulesState", [("rulesRoute", 'Maybe[Routes]'), ("rulesCompiler", 'Maybe[Compiler[Item[T.Any]]]')])):  #77 (line in Coconut source)
    """
    data RulesState = RulesState {rulesRoute :: Maybe Routes, rulesCompiler :: Maybe (Compiler SomeItem)}
    """  #83 (line in Coconut source)


    #: emptyRulesState :: RulesState
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('rulesRoute', 'rulesCompiler')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        rulesRoute: Maybe[Routes]  #77 (line in Coconut source)
        rulesCompiler: Maybe[Compiler[Item[T.Any]]]  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rulesRoute, rulesCompiler,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    def __new__(cls,  #77 (line in Coconut source)
        rulesRoute: Maybe[Routes]=Nothing(),  #78 (line in Coconut source)
        rulesCompiler: Maybe[Compiler[Item[T.Any]]]=Nothing()):  #79 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rulesRoute, rulesCompiler))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #77 (line in Coconut source)
        _field_defaults = {"rulesRoute": __new__.__defaults__[0], "rulesCompiler": __new__.__defaults__[1]}  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rulesRoute', 'rulesCompiler'))  #77 (line in Coconut source)

emptyRulesState: RulesState = RulesState()  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #90 (line in Coconut source)

def _asking(  #90 (line in Coconut source)
    func: _coconut.typing.Callable[[RulesRead], _coconut_typevar_A_0]  #91 (line in Coconut source)
    ) -> RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_0]:  #92 (line in Coconut source)
    return T.cast(  #92 (line in Coconut source)
        T.Any, asks(func))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #90 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_fields_Rules(_coconut.typing.Tuple['RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
        __match_args__ = ('unRules',)  #97 (line in Coconut source)
        def __new__(cls, unRules: 'RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_1]'):  #97 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def unRules(self) -> 'RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_1]':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_Rules(_coconut.NamedTuple("Rules", [("unRules", 'RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class Rules(_coconut_data_fields_Rules[_coconut_typevar_A_1], MonadNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #97 (line in Coconut source)
    """
    newtype Rules a = Rules {unRules :: RWST RulesRead RuleSet RulesState IO a}
    -- what a site consists of: match_, create, route, and compile_
    """  #101 (line in Coconut source)

    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('unRules',)  #97 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        unRules: RWST[RulesRead, RuleSet, RulesState, IO, _coconut_typevar_A_1]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unRules,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #97 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #97 (line in Coconut source)
        __iter_getitem__ = None  #97 (line in Coconut source)

    @staticmethod  #103 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def __getMetadata__(name: Identifier) -> Rules[Metadata]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(Rules.over)(  #104 (line in Coconut source)
            _asking(((lambda _coconut_obj: _coconut_obj.rulesProvider) if TYPE_CHECKING else _coconut.operator.attrgetter("rulesProvider"))).__bind__(  #105 (line in Coconut source)
                lambda provider: liftIO(resourceMetadata(provider, name))))  #106 (line in Coconut source)


    @staticmethod  #110 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def __getMatches__(pattern: Pattern) -> Rules[T.List[Identifier]]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(Rules.over)(  #111 (line in Coconut source)
            _asking(lambda read: filterMatches(pattern, resourceList(read.rulesProvider))))  #112 (line in Coconut source)


    @staticmethod  #115 (line in Coconut source)
    @_coconut_tco  #116 (line in Coconut source)
    def __getAllMetadata__(pattern: Pattern) -> Rules[T.List[(_coconut.typing.Tuple[Identifier, Metadata])]]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(Rules.__getMatches__(pattern).__bind__)(lambda names: mapM(  #117 (line in Coconut source)
            lambda name: Rules.__getMetadata__(name).__fmap__(lambda metadata: (name, metadata)),  #118 (line in Coconut source)
            names))  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #117 (line in Coconut source)
        ('unRules',))  #119 (line in Coconut source)

@do  #123 (line in Coconut source)
@_coconut_lazy_annotated  #124 (line in Coconut source)
async def runRules(rules: Rules[T.Any], provider: Provider) -> IO[RuleSet]:  #124 (line in Coconut source)
    """
    runRules :: Rules a -> Provider -> IO RuleSet
    -- where the first rule for an item is the one that counts
    """  #128 (line in Coconut source)
    _, _, rule_set = await runRWST(  #129 (line in Coconut source)
        Rules.resolve(rules).unRules, RulesRead(provider, [], Nothing()), emptyRulesState)  #130 (line in Coconut source)
    compilers = dict(reversed(rule_set.rulesCompilers))  #132 (line in Coconut source)
    return pure(rule_set._replace(  #133 (line in Coconut source)
        rulesCompilers=tuple(((name, compilers[name]) for name in sorted(compilers)))))  #134 (line in Coconut source)



__all__ = [  #138 (line in Coconut source)
    "RulesRead",  #139 (line in Coconut source)
    "Compilers",  #140 (line in Coconut source)
    "RuleSet",  #141 (line in Coconut source)
    "RulesState",  #142 (line in Coconut source)
    "emptyRulesState",  #143 (line in Coconut source)
    "Rules",  #144 (line in Coconut source)
    "runRules"]  #145 (line in Coconut source)
