#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7f38fdf6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Happy/Tables.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Happy.Tables: the states of a parser, and what it does in each of them
for each token. The states are those of LR(0), and the tokens that can come
after a rule are found as DeRemer and Pennello do for LALR(1).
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import error  #9 (line in Coconut source)
from prelude.Data.Graph import stronglyConnComp  #10 (line in Coconut source)
from prelude.Text.Happy.Grammar import CATCH  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import EOF  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import ERROR  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import Grammar  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import No  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import Prio  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import PrioLowest  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import Priority  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import Production  #11 (line in Coconut source)
from prelude.Text.Happy.Grammar import start_name  #11 (line in Coconut source)


#: Lr0 Int Int: a production's number, and how much of it there's been
if TYPE_CHECKING:  #17 (line in Coconut source)
    Item = _coconut.TypeAliasType("Item", '(_coconut.typing.Tuple[int, int])')  # type: _coconut.typing.TypeAlias  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    Item = _coconut_type_alias('Item', '(_coconut.typing.Tuple[int, int])', _coconut.globals())  #17 (line in Coconut source)



class LR0(_coconut.NamedTuple("LR0", [("items", '_coconut.typing.Sequence[Item]'), ("gotos", 'T.Mapping[str, int]')])):  #20 (line in Coconut source)
    """
    type ItemSetWithGotos = (Set Lr0Item, [(Name, Int)])
    -- a state: the places in productions that it can be at, and the next
    --  state for each symbol
    """  #25 (line in Coconut source)


    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('items', 'gotos')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        items: _coconut.typing.Sequence[Item]  #20 (line in Coconut source)
        gotos: T.Mapping[str, int]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items, gotos,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items', 'gotos'))  #20 (line in Coconut source)

class _coconut_union_Action(_coconut.union_base):  #28 (line in Coconut source)
    """
    data LRAction = LR'Shift Int Priority | LR'Reduce Int Priority | LR'Accept | LR'MustFail
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Shift], _coconut.typing.Type[Reduce], _coconut.typing.Type[Accept], _coconut.typing.Type[MustFail]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Action]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Shift', 'Reduce', 'Accept', 'MustFail')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Action = _coconut.class_named(_coconut_py_str('Action'))(_coconut_union_Action)  #28 (line in Coconut source)
class Shift(_coconut_union_Action, _coconut.NamedTuple("Shift", [("state", 'int')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('state',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        state: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #32 (line in Coconut source)
class Reduce(_coconut_union_Action, _coconut.NamedTuple("Reduce", [("rule", 'int')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('rule',)  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        rule: int  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rule,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rule',))  #33 (line in Coconut source)
class Accept(_coconut_union_Action, _coconut.collections.namedtuple("Accept", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class MustFail(_coconut_union_Action, _coconut.collections.namedtuple("MustFail", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #28 (line in Coconut source)
    Action: _coconut.typing.TypeAlias = Shift | Reduce | Accept | MustFail  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Action.__union_variants__ = (Shift, Reduce, Accept, MustFail)  #28 (line in Coconut source)
    _coconut_union_Action.__union__ = _coconut_union_Action  #28 (line in Coconut source)
    Action = _coconut_union_Action  #28 (line in Coconut source)

class Cell(_coconut.NamedTuple("Cell", [("best", 'Action'), ("priority", 'Priority'), ("others", '_coconut.typing.Sequence[Action]')])):  #38 (line in Coconut source)
    """
    LR'Multiple [LRAction] LRAction
    -- what to do for a token, and what else there could be, if nothing
    --  says which is right
    """  #43 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('best', 'priority', 'others')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        best: Action  #38 (line in Coconut source)
        priority: Priority  #38 (line in Coconut source)
        others: _coconut.typing.Sequence[Action]  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (best, priority, others,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('best', 'priority', 'others'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Mapping[str, Cell]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Mapping[str, Cell]', _coconut.globals())  #46 (line in Coconut source)



class Tables(_coconut.NamedTuple("Tables", [("grammar", 'Grammar'), ("states", '_coconut.typing.Sequence[LR0]'), ("actions", '_coconut.typing.Sequence[Row]'), ("defaults", '_coconut.typing.Sequence[(_coconut.typing.Optional[int])]')])):  #49 (line in Coconut source)
    """
    data Tables = Tables {lr0items, la_prop, la_spont, lookaheads, lr1items, gotoTable, lalrActionTable, conflicts}
    -- the defaults are the rules that states use for tokens that they don't
    --  have an action for
    """  #59 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('grammar', 'states', 'actions', 'defaults')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        grammar: Grammar  #49 (line in Coconut source)
        states: _coconut.typing.Sequence[LR0]  #49 (line in Coconut source)
        actions: _coconut.typing.Sequence[Row]  #49 (line in Coconut source)
        defaults: _coconut.typing.Sequence[(_coconut.typing.Optional[int])]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (grammar, states, actions, defaults,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def starting(self, name: str) -> int:  #61 (line in Coconut source)
        """The state that a start begins in."""  #62 (line in Coconut source)
        return _coconut_tail_call_of(self.grammar.starts.index)(name)  #63 (line in Coconut source)


    def conflicts(self) -> (_coconut.typing.Tuple[int, int]):  #65 (line in Coconut source)
        """
        countConflicts :: ActionTable -> (Array Int (Int, Int), (Int, Int))
        -- how many are shift/reduce, and how many reduce/reduce
        """  #69 (line in Coconut source)
        _coconut_where_cells_0 = [c for row in self.actions for c in row.values() if c.others]  #73 (line in Coconut source)


        # LR(0) states:


        return sum(((_coconut.isinstance)(c.best, Shift) for c in _coconut_where_cells_0)), sum(((_coconut.isinstance)(  #70 (line in Coconut source)
            c.best, Reduce) for c in _coconut_where_cells_0))  #71 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('grammar', 'states', 'actions', 'defaults'))  #73 (line in Coconut source)

def _firsts_of(g: Grammar) -> T.Mapping[str, _coconut.typing.Sequence[int]]:  #79 (line in Coconut source)
    """The numbers of each symbol's productions."""  #80 (line in Coconut source)
    return collectby(((lambda _coconut_obj: _coconut_obj[1].name) if TYPE_CHECKING else _coconut_forward_compose(_coconut_attritemgetter(None, (False, (1))), _coconut.operator.attrgetter("name"))), enumerate(g.productions), value_func=_coconut.operator.itemgetter((0)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_firsts_of)  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _begun(  #84 (line in Coconut source)
    ps: _coconut.typing.Sequence[Production],  #85 (line in Coconut source)
    by_name: T.Mapping[str, _coconut.typing.Sequence[int]],  #86 (line in Coconut source)
    seen: dict[str, None],  #87 (line in Coconut source)
    new: _coconut.typing.Sequence[str]  #88 (line in Coconut source)
    ) -> T.List[str]:  #89 (line in Coconut source)
    """The symbols that could be at the start of some others, which are among them."""  #90 (line in Coconut source)
    while True:  #84 (line in Coconut source)
        _coconut_where_here_0 = {s: None for s in new if s in by_name and s not in seen}  #97 (line in Coconut source)


        if not _coconut_where_here_0:  #91 (line in Coconut source)
            return [*seen,]  #91 (line in Coconut source)
        try:  #91 (line in Coconut source)
            _coconut_tre_check_0 = _begun is _coconut_recursive_func_0  #91 (line in Coconut source)
        except _coconut.NameError:  #91 (line in Coconut source)
            _coconut_tre_check_0 = False  #91 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #91 (line in Coconut source)
            (ps, by_name, seen, new,) = (  #91 (line in Coconut source)
                ps,  #92 (line in Coconut source)
                by_name,  #93 (line in Coconut source)
                {**seen, **_coconut_where_here_0},  #94 (line in Coconut source)
                [ps[r].symbols[0] for s in _coconut_where_here_0 for r in by_name[s] if ps[r].symbols],)  #95 (line in Coconut source)
            continue  #91 (line in Coconut source)
        else:  #91 (line in Coconut source)
            return _coconut_tail_call_of(_begun)(  #91 (line in Coconut source)
                ps,  #92 (line in Coconut source)
                by_name,  #93 (line in Coconut source)
                {**seen, **_coconut_where_here_0},  #94 (line in Coconut source)
                [ps[r].symbols[0] for s in _coconut_where_here_0 for r in by_name[s] if ps[r].symbols])  #95 (line in Coconut source)
        return None  #84 (line in Coconut source)

_coconut_recursive_func_0 = _begun  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begun)  #84 (line in Coconut source)


def states_of(g: Grammar) -> T.List[LR0]:  #100 (line in Coconut source)
    """
    genLR0Items :: Grammar e -> Precalc -> [ItemSetWithGotos]
    """  #103 (line in Coconut source)
    _coconut_where_ps_0 = g.productions  #108 (line in Coconut source)
    _coconut_where_by_name_0 = _firsts_of(g)  #109 (line in Coconut source)
    _coconut_where_begun_0 = {s: _begun(_coconut_where_ps_0, _coconut_where_by_name_0, {}, [s,]) for s in _coconut_where_by_name_0}  #110 (line in Coconut source)

    def _coconut_where_next_of_0(kernel: frozenset[Item]) -> T.Mapping[str, frozenset[Item]]:  #112 (line in Coconut source)
        return {x: frozenset(to) for x, to in collectby(_coconut.operator.itemgetter((0)),  #113 (line in Coconut source)
                [(_coconut_where_ps_0[r].symbols[dot], (r, dot + 1))  #116 (line in Coconut source)
                for r, dot in (*sorted(kernel), *(  #117 (line in Coconut source)
                    (r, 0) for s in dict.fromkeys(  #118 (line in Coconut source)
                        (s for i, at in sorted(kernel) for name in _coconut_where_ps_0[i].symbols[  #119 (line in Coconut source)
                            at:at + 1]  #120 (line in Coconut source)
                        for s in _coconut_where_begun_0.get(name, ())))  #122 (line in Coconut source)
                    for r in _coconut_where_by_name_0[s]))  #124 (line in Coconut source)
                if dot < len(_coconut_where_ps_0[r].symbols)],  #126 (line in Coconut source)
            value_func=_coconut.operator.itemgetter((1))  #128 (line in Coconut source)
            ).items()}  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_next_of_0, None, lambda: {"frozenset": lambda: frozenset, "Item": lambda: Item, "T": lambda: T, "str": lambda: str})  #112 (line in Coconut source)


    _coconut_where_found_0 = _explored(  #131 (line in Coconut source)
        _coconut_where_next_of_0, {}, [frozenset([(i, 0),]) for i, _ in enumerate(g.starts)])  #132 (line in Coconut source)
    _coconut_where_numbers_0 = {s: i for i, s in enumerate(_coconut_where_found_0)}  #134 (line in Coconut source)


    return [  #104 (line in Coconut source)
        LR0(sorted(s), {x: _coconut_where_numbers_0[to] for x, to in gotos.items()})  #105 (line in Coconut source)
        for s, gotos in _coconut_where_found_0.items()]  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(states_of)  #100 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _explored(  #137 (line in Coconut source)
    next_of: T.Any,  #138 (line in Coconut source)
    found: T.Mapping[T.Any, T.Any],  #139 (line in Coconut source)
    new: _coconut.typing.Sequence[T.Any]  #140 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #141 (line in Coconut source)
    while True:  #137 (line in Coconut source)
        _coconut_where_here_1 = {s: next_of(s) for s in dict.fromkeys(new) if s not in found}  #147 (line in Coconut source)


        # What can come next:


        if not _coconut_where_here_1:  #142 (line in Coconut source)
            return found  #142 (line in Coconut source)
        try:  #142 (line in Coconut source)
            _coconut_tre_check_0 = _explored is _coconut_recursive_func_1  #142 (line in Coconut source)
        except _coconut.NameError:  #142 (line in Coconut source)
            _coconut_tre_check_0 = False  #142 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #142 (line in Coconut source)
            (next_of, found, new,) = (  #142 (line in Coconut source)
                next_of,  #143 (line in Coconut source)
                {**found, **_coconut_where_here_1},  #144 (line in Coconut source)
                [to for gotos in _coconut_where_here_1.values() for to in gotos.values()],)  #145 (line in Coconut source)
            continue  #142 (line in Coconut source)
        else:  #142 (line in Coconut source)
            return _coconut_tail_call_of(_explored)(  #142 (line in Coconut source)
                next_of,  #143 (line in Coconut source)
                {**found, **_coconut_where_here_1},  #144 (line in Coconut source)
                [to for gotos in _coconut_where_here_1.values() for to in gotos.values()])  #145 (line in Coconut source)
        return None  #137 (line in Coconut source)

_coconut_recursive_func_1 = _explored  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explored)  #137 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    _Move = _coconut.TypeAliasType("_Move", '(_coconut.typing.Tuple[int, str])')  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _Move = _coconut_type_alias('_Move', '(_coconut.typing.Tuple[int, str])', _coconut.globals())  #153 (line in Coconut source)



@_coconut_tco  #156 (line in Coconut source)
def _nullable(ps: _coconut.typing.Sequence[Production], known: frozenset[str]) -> frozenset[str]:  #156 (line in Coconut source)
    """The symbols that can be nothing at all."""  #157 (line in Coconut source)
    while True:  #156 (line in Coconut source)
        _coconut_where_more_0 = frozenset((p.name for p in ps if known.issuperset(p.symbols)))  #159 (line in Coconut source)


        if _coconut_where_more_0 == known:  #158 (line in Coconut source)
            return known  #158 (line in Coconut source)
        try:  #158 (line in Coconut source)
            _coconut_tre_check_0 = _nullable is _coconut_recursive_func_2  #158 (line in Coconut source)
        except _coconut.NameError:  #158 (line in Coconut source)
            _coconut_tre_check_0 = False  #158 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #158 (line in Coconut source)
            (ps, known,) = (ps, _coconut_where_more_0,)  #158 (line in Coconut source)
            continue  #158 (line in Coconut source)
        else:  #158 (line in Coconut source)
            return _coconut_tail_call_of(_nullable)(ps, _coconut_where_more_0)  #158 (line in Coconut source)
        return None  #156 (line in Coconut source)

_coconut_recursive_func_2 = _nullable  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nullable)  #156 (line in Coconut source)


def _spread(  #162 (line in Coconut source)
    own: T.Mapping[_Move, frozenset[str]],  #163 (line in Coconut source)
    of: T.Mapping[_Move, _coconut.typing.Sequence[_Move]]  #164 (line in Coconut source)
    ) -> T.Mapping[_Move, frozenset[str]]:  #165 (line in Coconut source)
    """What each has, along with what all of those that it's connected to do."""  #166 (line in Coconut source)
    if TYPE_CHECKING:  #167 (line in Coconut source)
        _coconut_lambda_0 = (lambda done, group: ({  #169 (line in Coconut source)
                    **done,  #170 (line in Coconut source)
                    **dict.fromkeys(group, _all_of(own, of, done, group))}))  #171 (line in Coconut source)
    else:  #170 (line in Coconut source)
        def _coconut_lambda_0(done, group):  #170 (line in Coconut source)
            return {**done,  #170 (line in Coconut source)
                        **dict.fromkeys(group, _all_of(own, of, done, group))}  #171 (line in Coconut source)

    return reduce((  #167 (line in Coconut source)
            ((lambda done, group: ({  #169 (line in Coconut source)
                **done,  #170 (line in Coconut source)
                **dict.fromkeys(group, _all_of(own, of, done, group))})) if TYPE_CHECKING else _coconut_lambda_0)), [  #171 (line in Coconut source)
            list(c.__toList__())  #175 (line in Coconut source)
            for c in stronglyConnComp([(m, m, [*of.get(m, ()),]) for m in own])], {})  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_spread)  #162 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _all_of(own: T.Any, of: T.Any, done: T.Any, group: _coconut.typing.Sequence[_Move]) -> frozenset[str]:  #182 (line in Coconut source)
    return _coconut_tail_call_of(_coconut.frozenset().union)(  #183 (line in Coconut source)
        *(own[m] for m in group),  #184 (line in Coconut source)
        *(done[to] for m in group for to in of.get(m, ()) if to in done))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #182 (line in Coconut source)


def _path(states: _coconut.typing.Sequence[LR0], start: int, symbols: _coconut.typing.Sequence[str]) -> T.List[int]:  #189 (line in Coconut source)
    """The states from one on, through some symbols."""  #190 (line in Coconut source)
    return [*scan(lambda s, x: states[s].gotos[x], symbols, start),]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path)  #189 (line in Coconut source)


def _end_of(g: Grammar, start: int) -> str:  #194 (line in Coconut source)
    """What comes after all of a start: nothing, or anything that doesn't fit."""  #195 (line in Coconut source)
    return ERROR if g.starts[start] in g.partial else EOF  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end_of)  #194 (line in Coconut source)


def lookaheads(g: Grammar, states: _coconut.typing.Sequence[LR0]) -> T.Mapping[(_coconut.typing.Tuple[int, int]), frozenset[str]]:  #199 (line in Coconut source)
    """
    calcLookaheads :: Int -> [(Int, Lr0Item, NameSet)] -> Array Int [(Int, Lr0Item, NameSet)] -> Array Int [(Lr0Item, NameSet)]
    -- the tokens that a rule can be reduced for, by the state and the rule
    """  #203 (line in Coconut source)
    _coconut_where_ps_1 = g.productions  #210 (line in Coconut source)
    _coconut_where_by_name_1 = _firsts_of(g)  #211 (line in Coconut source)
    _coconut_where_empty_0 = _nullable(_coconut_where_ps_1, _coconut.frozenset())  #212 (line in Coconut source)
    _coconut_where_moves_0 = [  #213 (line in Coconut source)
        (s, x) for s, state in enumerate(states) for x in state.gotos if x in _coconut_where_by_name_1]  #214 (line in Coconut source)
    _coconut_where_direct_0 = {  #216 (line in Coconut source)
        (s, x): frozenset((t for t in states[to].gotos if t not in _coconut_where_by_name_1)) | (  #217 (line in Coconut source)
            frozenset([_end_of(g, s),])  #218 (line in Coconut source)
            if s < len(g.starts) and x == g.starts[s]  #219 (line in Coconut source)
            else _coconut.frozenset()) for  #220 (line in Coconut source)
        s, x in _coconut_where_moves_0 for to in [states[s].gotos[x],]}  #222 (line in Coconut source)
    _coconut_where_reads_0 = {  #224 (line in Coconut source)
        (s, x): [  #225 (line in Coconut source)
            (to, y)  #226 (line in Coconut source)
            for to in [states[s].gotos[x],]  #227 (line in Coconut source)
            for y in states[to].gotos  #228 (line in Coconut source)
            if y in _coconut_where_empty_0]  #229 (line in Coconut source)
        for s, x in _coconut_where_moves_0}  #231 (line in Coconut source)
    _coconut_where_walks_0 = [  #233 (line in Coconut source)
        (s, x, r, _path(states, s, _coconut_where_ps_1[r].symbols))  #234 (line in Coconut source)
        for s, x in  #235 (line in Coconut source)
        _coconut_where_moves_0 for r in _coconut_where_by_name_1[x]]  #236 (line in Coconut source)
    _coconut_where_includes_0 = collectby(_coconut.operator.itemgetter((0)), [  #238 (line in Coconut source)
        ((path[i], y), (s, x))  #239 (line in Coconut source)
        for s, x, r, path in  #240 (line in Coconut source)
        _coconut_where_walks_0 for i, y in enumerate(_coconut_where_ps_1[r].symbols)  #241 (line in Coconut source)
        if y in _coconut_where_by_name_1 and _coconut_where_empty_0.issuperset(_coconut_where_ps_1[r].symbols[i + 1:])]  #242 (line in Coconut source)
        , value_func=_coconut.operator.itemgetter((1)))  #243 (line in Coconut source)
    _coconut_where_follow_0 = _spread(_spread(_coconut_where_direct_0, _coconut_where_reads_0), _coconut_where_includes_0)  #244 (line in Coconut source)
    _coconut_where_back_0 = [((path[-1], r), (s, x)) for s, x, r, path in _coconut_where_walks_0]  #245 (line in Coconut source)


    # What to do:


    return collectby(_coconut.operator.itemgetter((0)),  #204 (line in Coconut source)
        [(at, _coconut_where_follow_0[m]) for at, m in _coconut_where_back_0],  #206 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)),  #207 (line in Coconut source)
        reduce_func=(_coconut.operator.or_))  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookaheads)  #199 (line in Coconut source)


if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _settled(a: Cell, b: Cell) -> Cell:  #251 (line in Coconut source)
        """
    res :: LRAction -> LRAction -> LRAction
    -- what to do when there are two things that could be done
    """  #251 (line in Coconut source)

        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, MustFail) and _coconut.bool():  #257 (line in Coconut source)
            _coconut_case_a_0 = a  #257 (line in Coconut source)
            return _coconut_case_a_0  #257 (line in Coconut source)
        if _coconut.isinstance(b, Cell) and _coconut.isinstance(b.best, MustFail) and _coconut.bool():  #258 (line in Coconut source)
            _coconut_case_b_0 = b  #258 (line in Coconut source)
            return _coconut_case_b_0  #258 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, Accept) and _coconut.bool():  #259 (line in Coconut source)
            _coconut_case_a_1 = a  #259 (line in Coconut source)
            return _coconut_case_a_1  #259 (line in Coconut source)
        if _coconut.isinstance(b, Cell) and _coconut.isinstance(b.best, Accept) and _coconut.bool():  #260 (line in Coconut source)
            _coconut_case_b_1 = b  #260 (line in Coconut source)
            return _coconut_case_b_1  #260 (line in Coconut source)
        _coconut_case_a_2 = _coconut_case_b_2 = _coconut_sentinel  #261 (line in Coconut source)
        if _coconut_case_a_2.best == _coconut_case_b_2.best:  #261 (line in Coconut source)
            return _coconut_case_a_2._replace(others=_unique([*_coconut_case_a_2.others, *_coconut_case_b_2.others]))  #261 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, Shift) and _coconut.bool():  #262 (line in Coconut source)
            _coconut_case_a_3 = a  #262 (line in Coconut source)
            return _settled(b, _coconut_case_a_3)  #262 (line in Coconut source)
        _coconut_case_match_to_0 = _chosen(a, b)  #263 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #265 (line in Coconut source)
            _coconut_case_match_check_0 = True  #265 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
            return Cell(MustFail(), No(), [])  #265 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
            if not TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #266 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #266 (line in Coconut source)
                    _coconut_match_set_name_best = _coconut.unmatched  #266 (line in Coconut source)
                    best = _coconut.unmatched  #266 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] is None):  #266 (line in Coconut source)
                    _coconut_match_set_name_best = _coconut_case_match_to_0[0]  #266 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_0:  #266 (line in Coconut source)
                    best = _coconut_match_set_name_best  #266 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #266 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (best, None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                return best._replace(others=_unique([*a.others, *b.others]))  #266 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #267 (line in Coconut source)
                if TYPE_CHECKING:  #267 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #267 (line in Coconut source)
                    _coconut_match_set_name_best = _coconut.unmatched  #267 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut.unmatched  #267 (line in Coconut source)
                    best = _coconut.unmatched  #267 (line in Coconut source)
                    other = _coconut.unmatched  #267 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #267 (line in Coconut source)
                    _coconut_match_set_name_best = _coconut_case_match_to_0[0]  #267 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_case_match_to_0[1]  #267 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #267 (line in Coconut source)
                if _coconut_case_match_check_0:  #267 (line in Coconut source)
                    best = _coconut_match_set_name_best  #267 (line in Coconut source)
                    other = _coconut_match_set_name_other  #267 (line in Coconut source)
                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #267 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (best, other)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
                return best._replace(  #267 (line in Coconut source)
                    others=_unique([T.cast(T.Any, other).best, *a.others, *b.others]))  #268 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #264 (line in Coconut source)
                if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #264 (line in Coconut source)
                    _coconut.match_already_handled()  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #264 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #264 (line in Coconut source)

        raise _coconut_MatchError('match _chosen(a, b):', _coconut_case_match_to_0)  #264 (line in Coconut source)

else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Cell', "b": 'Cell', "return": 'Cell'})  #251 (line in Coconut source)
    def _settled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """
    res :: LRAction -> LRAction -> LRAction
    -- what to do when there are two things that could be done
    """  #251 (line in Coconut source)
        while True:  #251 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #251 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
            if not _coconut_match_check_0:  #257 (line in Coconut source)
                if not TYPE_CHECKING:  #257 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Cell)) if _coconut_match_args_len == 2 else False  #257 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #257 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #257 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0]  #257 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #257 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, Cell)):  #257 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Cell and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Cell, 'Cell', 3)  #257 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #257 (line in Coconut source)
                                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #257 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_2, MustFail):  #257 (line in Coconut source)
                                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is MustFail and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, MustFail, 'MustFail', 0)  #257 (line in Coconut source)
                                    if _coconut_match_temp_3 is not None:  #257 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                            _coconut_match_check_0 = True  #257 (line in Coconut source)
                    if _coconut_match_check_0:  #257 (line in Coconut source)
                        a = _coconut_match_set_name_a  #257 (line in Coconut source)

                        return a  #257 (line in Coconut source)

            if not _coconut_match_check_0:  #258 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Cell):  #258 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4  #258 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Cell and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, Cell, 'Cell', 3)  #258 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #258 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #258 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, MustFail):  #258 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is MustFail and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, MustFail, 'MustFail', 0)  #258 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #258 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                                        _coconut_match_check_0 = True  #258 (line in Coconut source)
                if _coconut_match_check_0:  #258 (line in Coconut source)
                    b = _coconut_match_set_name_b  #258 (line in Coconut source)

                    return b  #258 (line in Coconut source)

            if not _coconut_match_check_0:  #259 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #259 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #259 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_args[0]  #259 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #259 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Cell)):  #259 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Cell and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, Cell, 'Cell', 3)  #259 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #259 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_temp_9[0]  #259 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_10, Accept):  #259 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Accept and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Accept, 'Accept', 0)  #259 (line in Coconut source)
                                    if _coconut_match_temp_11 is not None:  #259 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                            _coconut_match_check_0 = True  #259 (line in Coconut source)
                    if _coconut_match_check_0:  #259 (line in Coconut source)
                        a = _coconut_match_set_name_a  #259 (line in Coconut source)

                        return a  #259 (line in Coconut source)

            if not _coconut_match_check_0:  #260 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Cell):  #260 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_12  #260 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Cell and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, Cell, 'Cell', 3)  #260 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #260 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #260 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, Accept):  #260 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Accept and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Accept, 'Accept', 0)  #260 (line in Coconut source)
                                if _coconut_match_temp_15 is not None:  #260 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                        _coconut_match_check_0 = True  #260 (line in Coconut source)
                if _coconut_match_check_0:  #260 (line in Coconut source)
                    b = _coconut_match_set_name_b  #260 (line in Coconut source)

                    return b  #260 (line in Coconut source)

            if not _coconut_match_check_0:  #261 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #261 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #261 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #261 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_16  #261 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_17  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_0 = True  #261 (line in Coconut source)
                if _coconut_match_check_0:  #261 (line in Coconut source)
                    a = _coconut_match_set_name_a  #261 (line in Coconut source)
                    b = _coconut_match_set_name_b  #261 (line in Coconut source)
                    if a.best == b.best:  #261 (line in Coconut source)

                        return _coconut_tail_call_of(a._replace)(others=_unique([*a.others, *b.others]))  #261 (line in Coconut source)
                    else:  #261 (line in Coconut source)
                        _coconut_match_check_0 = False  #261 (line in Coconut source)

            if not _coconut_match_check_0:  #262 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #262 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #262 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Cell):  #262 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_18  #262 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Cell and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, Cell, 'Cell', 3)  #262 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_19  #262 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #262 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #262 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_21, Shift):  #262 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Shift and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, Shift, 'Shift', 1)  #262 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #262 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                        _coconut_match_check_0 = True  #262 (line in Coconut source)
                if _coconut_match_check_0:  #262 (line in Coconut source)
                    a = _coconut_match_set_name_a  #262 (line in Coconut source)
                    b = _coconut_match_set_name_b  #262 (line in Coconut source)

                    try:  #262 (line in Coconut source)
                        _coconut_tre_check_0 = _settled is _coconut_recursive_func_3  #262 (line in Coconut source)
                    except _coconut.NameError:  #262 (line in Coconut source)
                        _coconut_tre_check_0 = False  #262 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #262 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (b, a,), {}  #262 (line in Coconut source)
                        continue  #262 (line in Coconut source)
                    else:  #262 (line in Coconut source)
                        return _coconut_tail_call_of(_settled)(b, a)  #262 (line in Coconut source)


            if not _coconut_match_check_0:  #263 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #263 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #263 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_23  #263 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_24  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_0 = True  #263 (line in Coconut source)
                if _coconut_match_check_0:  #263 (line in Coconut source)
                    a = _coconut_match_set_name_a  #263 (line in Coconut source)
                    b = _coconut_match_set_name_b  #263 (line in Coconut source)

                    _coconut_case_match_to_0 = _chosen(a, b)  #264 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
                    if TYPE_CHECKING:  #265 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #265 (line in Coconut source)
                    if _coconut_case_match_to_0 is None:  #265 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #265 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #265 (line in Coconut source)
                        return Cell(MustFail(), No(), [])  #265 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #266 (line in Coconut source)
                        if not TYPE_CHECKING:  #266 (line in Coconut source)
                            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #266 (line in Coconut source)
                        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #266 (line in Coconut source)
                            if TYPE_CHECKING:  #266 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #266 (line in Coconut source)
                                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #266 (line in Coconut source)
                                _coconut_match_set_name_best = _coconut.unmatched  #266 (line in Coconut source)
                                best = _coconut.unmatched  #266 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[1] is None):  #266 (line in Coconut source)
                                _coconut_match_set_name_best = _coconut_case_match_to_0[0]  #266 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #266 (line in Coconut source)
                            if _coconut_case_match_check_0:  #266 (line in Coconut source)
                                best = _coconut_match_set_name_best  #266 (line in Coconut source)
                            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #266 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (best, None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #266 (line in Coconut source)
                            return _coconut_tail_call_of(best._replace)(others=_unique([*a.others, *b.others]))  #266 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #267 (line in Coconut source)
                        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #267 (line in Coconut source)
                            if TYPE_CHECKING:  #267 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #267 (line in Coconut source)
                                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #267 (line in Coconut source)
                                _coconut_match_set_name_best = _coconut.unmatched  #267 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut.unmatched  #267 (line in Coconut source)
                                best = _coconut.unmatched  #267 (line in Coconut source)
                                other = _coconut.unmatched  #267 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #267 (line in Coconut source)
                                _coconut_match_set_name_best = _coconut_case_match_to_0[0]  #267 (line in Coconut source)
                                _coconut_match_set_name_other = _coconut_case_match_to_0[1]  #267 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #267 (line in Coconut source)
                            if _coconut_case_match_check_0:  #267 (line in Coconut source)
                                best = _coconut_match_set_name_best  #267 (line in Coconut source)
                                other = _coconut_match_set_name_other  #267 (line in Coconut source)
                            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #267 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (best, other)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #267 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #267 (line in Coconut source)
                            return _coconut_tail_call_of(best._replace)(  #267 (line in Coconut source)
                                others=_unique([T.cast(T.Any, other).best, *a.others, *b.others]))  #268 (line in Coconut source)


                    if _coconut_case_match_check_0 is False:  #264 (line in Coconut source)
                        if TYPE_CHECKING:  #264 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #264 (line in Coconut source)
                            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #264 (line in Coconut source)
                                _coconut.match_already_handled()  #264 (line in Coconut source)
                            else:  #264 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #264 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #264 (line in Coconut source)

                    raise _coconut_MatchError('match _chosen(a, b):', _coconut_case_match_to_0)  #264 (line in Coconut source)


            if _coconut_match_check_0 is False:  #251 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _settled', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)
            return None  #251 (line in Coconut source)

    _coconut_recursive_func_3 = _settled  #251 (line in Coconut source)



def _unique(actions: _coconut.typing.Sequence[Action]) -> _coconut.typing.Sequence[Action]:  #272 (line in Coconut source)
    return list(dict.fromkeys(actions))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unique)  #272 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    def _chosen(a: Cell, b: Cell) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Cell, _coconut.typing.Optional[Cell]])]:  #275 (line in Coconut source)
        """The one that goes first, and the other if that's only a guess; or None for neither."""  #275 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #278 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.is_instance(a.priority, _coconut_case_instance_0) and _coconut.isinstance(b, Cell) and _coconut.isinstance(b.best, Reduce) and _coconut.is_instance(b.priority, _coconut_case_instance_1) and _coconut.bool():  #278 (line in Coconut source)
            _coconut_case_a_4 = a  #278 (line in Coconut source)
            _coconut_case_b_3 = b  #278 (line in Coconut source)
            return _coconut_case_b_3, _coconut_case_a_4  #278 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #279 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #279 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.is_instance(a.priority, _coconut_case_instance_2) and _coconut.isinstance(b, Cell) and _coconut.is_instance(b.priority, _coconut_case_instance_3) and _coconut.bool():  #279 (line in Coconut source)
            return None  #279 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #280 (line in Coconut source)
        if _coconut.isinstance(b, Cell) and _coconut.is_instance(b.priority, _coconut_case_instance_4) and _coconut.bool():  #280 (line in Coconut source)
            _coconut_case_a_5 = _coconut_sentinel  #280 (line in Coconut source)
            return _coconut_case_a_5, None  #280 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(PrioLowest, _coconut.typing.cast(PrioLowest, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #281 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.is_instance(a.priority, _coconut_case_instance_5) and _coconut.bool():  #281 (line in Coconut source)
            _coconut_case_b_4 = _coconut_sentinel  #281 (line in Coconut source)
            return _coconut_case_b_4, None  #281 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, Reduce) and _coconut.isinstance(a.priority,  #282 (line in Coconut source)
            Prio) and _coconut.isinstance(b, Cell) and _coconut.isinstance(b.best,  #282 (line in Coconut source)
            Reduce) and _coconut.isinstance(b.priority,  #282 (line in Coconut source)
            Prio) and _coconut.bool():  #282 (line in Coconut source)
            _coconut_case_r_0 = a.best.rule  #282 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prio)(a.priority))[1]  #282 (line in Coconut source)
            _coconut_case_a_6 = a  #282 (line in Coconut source)
            _coconut_case_s_0 = b.best.rule  #282 (line in Coconut source)
            _coconut_case_j_0 = _coconut.data_fields_tuple(_coconut.fields_of(Prio)(b.priority))[1]  #282 (line in Coconut source)
            _coconut_case_b_5 = b  #282 (line in Coconut source)
            return (  #282 (line in Coconut source)
                (_coconut_case_b_5, None) if _coconut_case_i_0 < _coconut_case_j_0 else (_coconut_case_a_6, _coconut_case_b_5) if _coconut_case_r_0 < _coconut_case_s_0 else (_coconut_case_b_5, _coconut_case_a_6))  #283 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, Reduce) and _coconut.isinstance(a.priority, Prio) and _coconut.isinstance(b, Cell) and _coconut.isinstance(b.priority, Prio) and _coconut.bool():  #285 (line in Coconut source)
            assoc = _coconut.data_fields_tuple(_coconut.fields_of(Prio)(a.priority))[0]  #285 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prio)(a.priority))[1]  #285 (line in Coconut source)
            _coconut_case_a_7 = a  #285 (line in Coconut source)
            _coconut_case_j_1 = _coconut.data_fields_tuple(_coconut.fields_of(Prio)(b.priority))[1]  #285 (line in Coconut source)
            _coconut_case_b_6 = b  #287 (line in Coconut source)
            return ((_coconut_case_b_6, None) if _coconut_case_i_1 < _coconut_case_j_1 else (_coconut_case_a_7, None) if _coconut_case_i_1 > _coconut_case_j_1 or assoc == "left"  #287 (line in Coconut source)
                else (_coconut_case_b_6, None) if assoc == "right"  #288 (line in Coconut source)
                else None)  #289 (line in Coconut source)
        if _coconut.isinstance(a, Cell) and _coconut.isinstance(a.best, Reduce) and _coconut.isinstance(b, Cell) and _coconut.isinstance(b.best,  #291 (line in Coconut source)
            Reduce) and _coconut.bool():  #291 (line in Coconut source)
            _coconut_case_r_1 = a.best.rule  #291 (line in Coconut source)
            _coconut_case_a_8 = a  #291 (line in Coconut source)
            _coconut_case_s_1 = b.best.rule  #291 (line in Coconut source)
            _coconut_case_b_7 = b  #291 (line in Coconut source)
            return ((_coconut_case_a_8, _coconut_case_b_7) if _coconut_case_r_1 < _coconut_case_s_1 else (_coconut_case_b_7, _coconut_case_a_8))  #291 (line in Coconut source)
        _coconut_case_a_9 = _coconut_case_b_8 = _coconut_sentinel  #294 (line in Coconut source)
        return _coconut_case_b_8, _coconut_case_a_9  #294 (line in Coconut source)


else:  #275 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'Cell', "b": 'Cell', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Cell, _coconut.typing.Optional[Cell]])]'})  #275 (line in Coconut source)
    def _chosen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
        """The one that goes first, and the other if that's only a guess; or None for neither."""  #275 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #275 (line in Coconut source)
        if not TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_26 = _coconut_sentinel  #275 (line in Coconut source)
        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #278 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #278 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_27, Cell)) and (_coconut.isinstance(_coconut_match_temp_28, Cell)):  #278 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_27  #278 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Cell and _coconut.len(_coconut_match_temp_27) == 3 else _coconut_match_data_fields(_coconut_match_temp_27, Cell, 'Cell', 3)  #278 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_28  #278 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is Cell and _coconut.len(_coconut_match_temp_28) == 3 else _coconut_match_data_fields(_coconut_match_temp_28, Cell, 'Cell', 3)  #278 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #278 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_29[1]  #278 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_30[0]  #278 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_30[1]  #278 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_31, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))) and (_coconut.isinstance(_coconut_match_temp_32, Reduce)) and (_coconut.isinstance(_coconut_match_temp_33, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))):  #278 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_31, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Reduce and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Reduce, 'Reduce', 1)  #278 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_33, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                            if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None) and (_coconut_match_temp_36 is not None):  #278 (line in Coconut source)
                                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                                    _coconut_match_check_1 = True  #278 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #278 (line in Coconut source)
                                _coconut_match_check_1 = None  #278 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_31, PrioLowest, 'PrioLowest', 0, ())  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                a = _coconut_match_set_name_a  #278 (line in Coconut source)
                b = _coconut_match_set_name_b  #278 (line in Coconut source)

                return b, a  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 2:  #279 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #279 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_37, Cell)) and (_coconut.isinstance(_coconut_match_temp_38, Cell)):  #279 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Cell and _coconut.len(_coconut_match_temp_37) == 3 else _coconut_match_data_fields(_coconut_match_temp_37, Cell, 'Cell', 3)  #279 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is Cell and _coconut.len(_coconut_match_temp_38) == 3 else _coconut_match_data_fields(_coconut_match_temp_38, Cell, 'Cell', 3)  #279 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #279 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[1]  #279 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_40[1]  #279 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_41, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))) and (_coconut.isinstance(_coconut_match_temp_42, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))):  #279 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_41, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_42, PrioLowest, 'PrioLowest', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                            if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_25 is not None):  #279 (line in Coconut source)
                                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                    _coconut_match_check_1 = True  #279 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #279 (line in Coconut source)
                                _coconut_match_check_1 = None  #279 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_41, PrioLowest, 'PrioLowest', 0, ())  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)

                return None  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[1]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Cell):  #280 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Cell and _coconut.len(_coconut_match_temp_43) == 3 else _coconut_match_data_fields(_coconut_match_temp_43, Cell, 'Cell', 3)  #280 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #280 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[1]  #280 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_25 is _coconut_match_temp_45 or _coconut.isinstance(_coconut_match_temp_45, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))):  #280 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, PrioLowest, 'PrioLowest', 0) if TYPE_CHECKING or _coconut_match_temp_25 is not _coconut_match_temp_45 else _coconut_match_temp_45  # type: _coconut_matched_fields  #280 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #280 (line in Coconut source)
                                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                    _coconut_match_check_1 = True  #280 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #280 (line in Coconut source)
                                _coconut_match_check_1 = None  #280 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_45, PrioLowest, 'PrioLowest', 0, ())  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                a = _coconut_match_set_name_a  #280 (line in Coconut source)

                return a, None  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #281 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Cell):  #281 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Cell and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, Cell, 'Cell', 3)  #281 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_48  #281 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #281 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[1]  #281 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_match_temp_50 or _coconut.isinstance(_coconut_match_temp_50, PrioLowest if TYPE_CHECKING or _coconut_type(PrioLowest) is _coconut_type else _coconut_checkable(PrioLowest))):  #281 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, PrioLowest, 'PrioLowest', 0) if TYPE_CHECKING or _coconut_match_temp_26 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #281 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #281 (line in Coconut source)
                                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                    _coconut_match_check_1 = True  #281 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #281 (line in Coconut source)
                                _coconut_match_check_1 = None  #281 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_50, PrioLowest, 'PrioLowest', 0, ())  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                b = _coconut_match_set_name_b  #281 (line in Coconut source)

                return b, None  #281 (line in Coconut source)

        if not _coconut_match_check_1:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #282 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #282 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_52, Cell)) and (_coconut.isinstance(_coconut_match_temp_53, Cell)):  #282 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_52  #282 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Cell and _coconut.len(_coconut_match_temp_52) == 3 else _coconut_match_data_fields(_coconut_match_temp_52, Cell, 'Cell', 3)  #282 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_53  #282 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Cell and _coconut.len(_coconut_match_temp_53) == 3 else _coconut_match_data_fields(_coconut_match_temp_53, Cell, 'Cell', 3)  #282 (line in Coconut source)
                    if (_coconut_match_temp_54 is not None) and (_coconut_match_temp_55 is not None):  #282 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_54[0]  #282 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_54[1]  #282 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_55[0]  #282 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_55[1]  #282 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_56, Reduce)) and (_coconut.isinstance(_coconut_match_temp_57, Prio if TYPE_CHECKING or _coconut_type(Prio) is _coconut_type else _coconut_checkable(Prio))) and (_coconut.isinstance(_coconut_match_temp_58, Reduce)) and (_coconut.isinstance(_coconut_match_temp_59, Prio if TYPE_CHECKING or _coconut_type(Prio) is _coconut_type else _coconut_checkable(Prio))):  #282 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Reduce and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, Reduce, 'Reduce', 1)  #282 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_57, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Reduce and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, Reduce, 'Reduce', 1)  #282 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_59, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                            if (_coconut_match_temp_60 is not None) and (_coconut_match_temp_61 is not None) and (_coconut_match_temp_62 is not None) and (_coconut_match_temp_63 is not None):  #282 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_60[0]  #282 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_61[1]  #282 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_62[0]  #282 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_63[1]  #282 (line in Coconut source)
                                if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                    _coconut_match_check_1 = True  #282 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #282 (line in Coconut source)
                                _coconut_match_check_1 = None  #282 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_57, Prio, 'Prio', 2, ())  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                a = _coconut_match_set_name_a  #282 (line in Coconut source)
                r = _coconut_match_set_name_r  #282 (line in Coconut source)
                i = _coconut_match_set_name_i  #282 (line in Coconut source)
                b = _coconut_match_set_name_b  #282 (line in Coconut source)
                s = _coconut_match_set_name_s  #282 (line in Coconut source)
                j = _coconut_match_set_name_j  #282 (line in Coconut source)

                return ((b, None) if i < j else (a, b) if r < s else (b, a))  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #285 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #285 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_64, Cell)) and (_coconut.isinstance(_coconut_match_temp_65, Cell)):  #285 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_64  #285 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Cell and _coconut.len(_coconut_match_temp_64) == 3 else _coconut_match_data_fields(_coconut_match_temp_64, Cell, 'Cell', 3)  #285 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_65  #285 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Cell and _coconut.len(_coconut_match_temp_65) == 3 else _coconut_match_data_fields(_coconut_match_temp_65, Cell, 'Cell', 3)  #285 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and (_coconut_match_temp_67 is not None):  #285 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_66[0]  #285 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_66[1]  #285 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_67[1]  #285 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_68, Reduce)) and (_coconut.isinstance(_coconut_match_temp_69, Prio if TYPE_CHECKING or _coconut_type(Prio) is _coconut_type else _coconut_checkable(Prio))) and (_coconut.isinstance(_coconut_match_temp_70, Prio if TYPE_CHECKING or _coconut_type(Prio) is _coconut_type else _coconut_checkable(Prio))):  #285 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Reduce and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Reduce, 'Reduce', 1)  #285 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut_match_fields(_coconut_match_temp_69, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_70, Prio, 'Prio', 2)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                            if (_coconut_match_temp_71 is not None) and (_coconut_match_temp_72 is not None) and (_coconut_match_temp_73 is not None):  #285 (line in Coconut source)
                                _coconut_match_set_name_assoc = _coconut_match_temp_72[0]  #285 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_72[1]  #285 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_73[1]  #285 (line in Coconut source)
                                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                    _coconut_match_check_1 = True  #285 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_72 is None:  #285 (line in Coconut source)
                                _coconut_match_check_1 = None  #285 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_69, Prio, 'Prio', 2, ())  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                a = _coconut_match_set_name_a  #285 (line in Coconut source)
                assoc = _coconut_match_set_name_assoc  #285 (line in Coconut source)
                i = _coconut_match_set_name_i  #285 (line in Coconut source)
                b = _coconut_match_set_name_b  #285 (line in Coconut source)
                j = _coconut_match_set_name_j  #285 (line in Coconut source)

                return ((b, None) if i < j  #286 (line in Coconut source)
                    else (a, None) if i > j or assoc == "left"  #287 (line in Coconut source)
                    else (b, None) if assoc == "right"  #288 (line in Coconut source)
                    else None)  #289 (line in Coconut source)

        if not _coconut_match_check_1:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #291 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #291 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_74, Cell)) and (_coconut.isinstance(_coconut_match_temp_75, Cell)):  #291 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_74  #291 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Cell and _coconut.len(_coconut_match_temp_74) == 3 else _coconut_match_data_fields(_coconut_match_temp_74, Cell, 'Cell', 3)  #291 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_75  #291 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is Cell and _coconut.len(_coconut_match_temp_75) == 3 else _coconut_match_data_fields(_coconut_match_temp_75, Cell, 'Cell', 3)  #291 (line in Coconut source)
                    if (_coconut_match_temp_76 is not None) and (_coconut_match_temp_77 is not None):  #291 (line in Coconut source)
                        _coconut_match_temp_78 = _coconut_match_temp_76[0]  #291 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_77[0]  #291 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_78, Reduce)) and (_coconut.isinstance(_coconut_match_temp_79, Reduce)):  #291 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Reduce and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, Reduce, 'Reduce', 1)  #291 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Reduce and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, Reduce, 'Reduce', 1)  #291 (line in Coconut source)
                            if (_coconut_match_temp_80 is not None) and (_coconut_match_temp_81 is not None):  #291 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_80[0]  #291 (line in Coconut source)
                                _coconut_match_set_name_s = _coconut_match_temp_81[0]  #291 (line in Coconut source)
                                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                                    _coconut_match_check_1 = True  #291 (line in Coconut source)
            if _coconut_match_check_1:  #291 (line in Coconut source)
                a = _coconut_match_set_name_a  #291 (line in Coconut source)
                r = _coconut_match_set_name_r  #291 (line in Coconut source)
                b = _coconut_match_set_name_b  #291 (line in Coconut source)
                s = _coconut_match_set_name_s  #291 (line in Coconut source)

                return ((a, b) if r < s else (b, a))  #292 (line in Coconut source)

        if not _coconut_match_check_1:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #294 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #294 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_82  #294 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_83  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                a = _coconut_match_set_name_a  #294 (line in Coconut source)
                b = _coconut_match_set_name_b  #294 (line in Coconut source)

                return b, a  #294 (line in Coconut source)



        if not _coconut_match_check_1:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chosen', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #275 (line in Coconut source)




def _row(  #297 (line in Coconut source)
    g: Grammar,  #298 (line in Coconut source)
    state: LR0,  #299 (line in Coconut source)
    ahead: T.Mapping[int, frozenset[str]],  #300 (line in Coconut source)
    terminals: _coconut.typing.Sequence[str]  #301 (line in Coconut source)
    ) -> Row:  #302 (line in Coconut source)
    """
    genActionTable :: Grammar e -> ([Name] -> NameSet) -> [Lr1State] -> ActionTable
    """  #305 (line in Coconut source)
    _coconut_where_shifts_0 = [  #307 (line in Coconut source)
        (t, Cell(Shift(to), g.priorities.get(t[1:-1], No()), []))  #308 (line in Coconut source)
        for t, to in state.gotos.items() if t[0] == "'" or t in (ERROR, CATCH)]  #309 (line in Coconut source)
    _coconut_where_accepts_0 = [  #311 (line in Coconut source)
        (_end_of(g, r), Cell(Accept(), No(), []))  #312 (line in Coconut source)
        for r, dot in state.items if r < len(g.starts) and dot == 1]  #313 (line in Coconut source)
    _coconut_where_reduces_0 = [  #315 (line in Coconut source)
        (t, Cell(Reduce(r), g.productions[r].priority, []))  #316 (line in Coconut source)
        for r, tokens in sorted(ahead.items()) for t in tokens if t != CATCH]  #317 (line in Coconut source)
    _coconut_where_cells_1 = collectby(_coconut.operator.itemgetter((0)), [*_coconut_where_accepts_0, *_coconut_where_shifts_0, *_coconut_where_reduces_0]  #319 (line in Coconut source)
        , value_func=_coconut.operator.itemgetter((1)), reduce_func=_settled)  #320 (line in Coconut source)


    return {t: _coconut_where_cells_1[t] for t in terminals if t in _coconut_where_cells_1}  #306 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_row)  #297 (line in Coconut source)


def _default(row: Row) -> _coconut.typing.Optional[int]:  #324 (line in Coconut source)
    """
    getDefault :: [(Name, LRAction)] -> LRAction
    -- the rule to use when there isn't anything else to do
    """  #328 (line in Coconut source)
    _coconut_where_catches_0 = CATCH in row and (_coconut.isinstance)(row[CATCH].best, Shift)  #336 (line in Coconut source)


    _coconut_case_match_to_1 = row.get(ERROR)  #329 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #330 (line in Coconut source)
    if not TYPE_CHECKING:  #330 (line in Coconut source)
        _coconut_case_fact_2 = _coconut.isinstance(_coconut_case_match_to_1, Cell)  #330 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_2:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #330 (line in Coconut source)
            _coconut_match_set_name_r = _coconut.unmatched  #330 (line in Coconut source)
            r = _coconut.unmatched  #330 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Cell)):  #330 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Cell and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, Cell, 'Cell', 3)  #330 (line in Coconut source)
            if _coconut_match_temp_84 is not None:  #330 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_temp_84[0]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Reduce):  #330 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is Reduce and _coconut.len(_coconut_match_temp_85) == 1 else _coconut_match_data_fields(_coconut_match_temp_85, Reduce, 'Reduce', 1)  #330 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_86[0]  #330 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #330 (line in Coconut source)
        if _coconut_case_match_check_1:  #330 (line in Coconut source)
            r = _coconut_match_set_name_r  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #330 (line in Coconut source)
        return r  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #331 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2:  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #331 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Cell)):  #331 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Cell and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, Cell, 'Cell', 3)  #331 (line in Coconut source)
                if _coconut_match_temp_87 is not None:  #331 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
            return None  #331 (line in Coconut source)
    return None if _coconut_where_catches_0 else next(  #332 (line in Coconut source)
        (c.best.rule for c in row.values() if (_coconut.isinstance)(c.best, Reduce)), None)  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #324 (line in Coconut source)


def genTables(g: Grammar) -> Tables:  #339 (line in Coconut source)
    """
    genTables :: (e -> [Name]) -> Grammar e -> Tables
    """  #342 (line in Coconut source)
    _coconut_where_states_0 = states_of(g)  #344 (line in Coconut source)
    _coconut_where_ahead_0 = collectby(  #345 (line in Coconut source)
        _coconut.operator.itemgetter((0)),  #346 (line in Coconut source)
        [(s, (r, ts)) for (s, r), ts in lookaheads(g, _coconut_where_states_0).items()],  #347 (line in Coconut source)
        value_func=_coconut.operator.itemgetter((1)))  #348 (line in Coconut source)
    _coconut_where_terminals_0 = g.terminals()  #350 (line in Coconut source)
    _coconut_where_rows_0 = [  #351 (line in Coconut source)
        _row(g, state, dict(_coconut_where_ahead_0.get(s, ())), _coconut_where_terminals_0)  #352 (line in Coconut source)
        for s, state in enumerate(_coconut_where_states_0)]  #353 (line in Coconut source)


    # Unused things:


    return Tables(g, _coconut_where_states_0, _coconut_where_rows_0, [*map(_default, _coconut_where_rows_0),])  #343 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genTables)  #339 (line in Coconut source)


def unused(t: Tables) -> (_coconut.typing.Tuple[T.List[int], T.List[str]]):  #360 (line in Coconut source)
    """
    (redundancies :: ([Int], [String])) in Tables
    -- the rules and the tokens that are never used
    """  #364 (line in Coconut source)
    _coconut_where_reduced_0 = {  #370 (line in Coconut source)
        a.rule for row in t.actions for c in row.values() for a in (  #371 (line in Coconut source)
            c.best,  #372 (line in Coconut source)
            *c.others)  #373 (line in Coconut source)
        if (_coconut.isinstance)(a, Reduce)}  #375 (line in Coconut source)
    _coconut_where_shifted_0 = {  #377 (line in Coconut source)
        x for row in t.actions for x, c in row.items() for a in (c.best, *c.others)  #378 (line in Coconut source)
        if (_coconut.isinstance)(a, Shift)}  #379 (line in Coconut source)


    # For people:


    return [  #365 (line in Coconut source)
        r  #366 (line in Coconut source)
        for r in range(len(t.grammar.starts), len(t.grammar.productions))  #367 (line in Coconut source)
        if r not in _coconut_where_reduced_0], [  #368 (line in Coconut source)
        x[1:-1] for x in t.grammar.tokens if x not in _coconut_where_shifted_0]  #369 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(unused)  #360 (line in Coconut source)


def info(t: Tables) -> str:  #386 (line in Coconut source)
    """
    genInfoFile :: [Set Lr0Item] -> Grammar e -> ActionTable -> GotoTable -> ... -> String
    -- what's in the file that happy --info makes: the grammar, and what the
    --  parser does in each of its states
    """  #391 (line in Coconut source)
    return "\n".join([  #392 (line in Coconut source)
        *_conflicts_info(t),  #393 (line in Coconut source)
        _banner("Grammar"), *(  #394 (line in Coconut source)
            _padded(50, f"\t{p}") + f"  ({i})"  #396 (line in Coconut source)
            for i, p in enumerate(t.grammar.productions)),  #397 (line in Coconut source)
        _banner("Terminals"),  #399 (line in Coconut source)
        *("\t" + x for x in t.grammar.tokens),  #400 (line in Coconut source)
        _banner("Non-terminals"), *(  #401 (line in Coconut source)
            "\t" + _padded(15, x) + (  #403 (line in Coconut source)
                " rule  " if len(rs) == 1 else " rules "  #404 (line in Coconut source)
            ) + ", ".join(_coconut.map(str, rs))  #405 (line in Coconut source)
            for x, rs in _firsts_of(t.grammar).items()),  #406 (line in Coconut source)
        _banner("States"),  #408 (line in Coconut source)
        *(line for s, state in enumerate(t.states) for line in _state_info(t, s, state)),  #409 (line in Coconut source)
        _banner("Grammar Totals"),  #410 (line in Coconut source)
        f"Number of rules: {len(t.grammar.productions)}",  #411 (line in Coconut source)
        f"Number of terminals: {len(t.grammar.tokens)}",  #412 (line in Coconut source)
        f"Number of non-terminals: {len(t.grammar.nonterminals())}",  #413 (line in Coconut source)
        f"Number of states: {len(t.states)}",  #414 (line in Coconut source)
        ""])  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(info)  #386 (line in Coconut source)


def _conflicts_info(t: Tables) -> T.List[str]:  #419 (line in Coconut source)
    _coconut_where_rules_0, _coconut_where_tokens_0 = unused(t)  #434 (line in Coconut source)


    return [*(f"state {s} contains {' and '.join(found)}."  #421 (line in Coconut source)
            for s, row in enumerate(t.actions)  #422 (line in Coconut source)
            for sr, rr in [_counted(row),]  #423 (line in Coconut source)
            for found in [[  #424 (line in Coconut source)
                f"{n} {kind} conflicts"  #425 (line in Coconut source)
                for n, kind in ((sr, "shift/reduce"), (rr, "reduce/reduce"))  #426 (line in Coconut source)
                if n],]  #427 (line in Coconut source)
            if found),  #429 (line in Coconut source)
        *(f"rule {r} is unused" for r in _coconut_where_rules_0),  #431 (line in Coconut source)
        *(f"terminal {x} is unused" for x in _coconut_where_tokens_0)]  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_conflicts_info)  #419 (line in Coconut source)


def _counted(row: Row) -> (_coconut.typing.Tuple[int, int]):  #437 (line in Coconut source)
    _coconut_where_cells_2 = [c for c in row.values() if c.others]  #441 (line in Coconut source)


    return (sum(((_coconut.isinstance)(c.best, Shift) for c in _coconut_where_cells_2)),  #438 (line in Coconut source)
        sum(((_coconut.isinstance)(c.best, Reduce) for c in _coconut_where_cells_2)))  #439 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #437 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def _padded(n: int, s: str) -> str:  #444 (line in Coconut source)
    return _coconut_tail_call_of(s.ljust)(n)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #444 (line in Coconut source)


def _banner(s: str) -> str:  #447 (line in Coconut source)
    return f"{'-' * 77}\n{s}\n{'-' * 77}"  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_banner)  #447 (line in Coconut source)


def _state_info(t: Tables, s: int, state: LR0) -> T.List[str]:  #450 (line in Coconut source)
    return [f"State {s}",  #451 (line in Coconut source)
        "", *(  #452 (line in Coconut source)
            _padded(  #454 (line in Coconut source)
                50, f"\t{p.name} -> {' '.join([*p.symbols[:dot], '.', *p.symbols[dot:]])}")  #455 (line in Coconut source)
            + f"   (rule {r})"  #457 (line in Coconut source)
            for r, dot in state.items  #458 (line in Coconut source)
            for p in [t.grammar.productions[r],]),  #459 (line in Coconut source)
        "",  #461 (line in Coconut source)
        *("\t" + _padded(15, x) + _cell_info(c) for x, c in t.actions[s].items()),  #462 (line in Coconut source)
        "", *(  #463 (line in Coconut source)
            "\t" + _padded(15, x) + f"goto state {to}"  #465 (line in Coconut source)
            for x, to in state.gotos.items() if x not in t.actions[s]),  #466 (line in Coconut source)
        ""]  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_state_info)  #450 (line in Coconut source)


def _cell_info(c: Cell) -> str:  #472 (line in Coconut source)
    return "\n".join([_action_info(c.best), *(f"\t\t\t({_action_info(a)})" for a in c.others)])  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cell_info)  #472 (line in Coconut source)


if TYPE_CHECKING:  #476 (line in Coconut source)
    def _action_info(a: Action) -> str:  #476 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #476 (line in Coconut source)
            if _coconut.isinstance(a, Shift) or _coconut.isinstance(a, Reduce) or _coconut.isinstance(a, Accept) or _coconut.isinstance(a, MustFail):  #476 (line in Coconut source)
                pass  #476 (line in Coconut source)
            else:  #476 (line in Coconut source)
                _coconut.match_must_be_total(a)  #476 (line in Coconut source)
        if _coconut.isinstance(a, Shift):  #478 (line in Coconut source)
            _coconut_case_n_0 = a.state  #478 (line in Coconut source)
            return f"shift, and enter state {_coconut_case_n_0}"  #478 (line in Coconut source)
        if _coconut.isinstance(a, Reduce):  #479 (line in Coconut source)
            _coconut_case_n_1 = a.rule  #479 (line in Coconut source)
            return f"reduce using rule {_coconut_case_n_1}"  #479 (line in Coconut source)
        if _coconut.isinstance(a, Accept):  #480 (line in Coconut source)
            return "accept"  #480 (line in Coconut source)
        if _coconut.isinstance(a, MustFail):  #481 (line in Coconut source)
            return "fail"  #481 (line in Coconut source)


        raise _coconut.NotImplementedError  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    @_coconut_match_params('1 a', {"a": 'Action', "return": 'str'})  #476 (line in Coconut source)
    def _action_info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #476 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #476 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #476 (line in Coconut source)
        if not _coconut_match_check_2:  #478 (line in Coconut source)
            if _coconut_match_args_len == 1:  #478 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #478 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, Shift):  #478 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is Shift and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, Shift, 'Shift', 1)  #478 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #478 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_89[0]  #478 (line in Coconut source)
                        if not _coconut_match_kwargs:  #478 (line in Coconut source)
                            _coconut_match_check_2 = True  #478 (line in Coconut source)
            if _coconut_match_check_2:  #478 (line in Coconut source)
                n = _coconut_match_set_name_n  #478 (line in Coconut source)

                return f"shift, and enter state {n}"  #478 (line in Coconut source)

        if not _coconut_match_check_2:  #479 (line in Coconut source)
            if _coconut_match_args_len == 1:  #479 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Reduce):  #479 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is Reduce and _coconut.len(_coconut_match_temp_90) == 1 else _coconut_match_data_fields(_coconut_match_temp_90, Reduce, 'Reduce', 1)  #479 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_91[0]  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_2 = True  #479 (line in Coconut source)
            if _coconut_match_check_2:  #479 (line in Coconut source)
                n = _coconut_match_set_name_n  #479 (line in Coconut source)

                return f"reduce using rule {n}"  #479 (line in Coconut source)

        if not _coconut_match_check_2:  #480 (line in Coconut source)
            if _coconut_match_args_len == 1:  #480 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0]  #480 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, Accept):  #480 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_temp_92 if _coconut_type(_coconut_match_temp_92) is Accept and _coconut.len(_coconut_match_temp_92) == 0 else _coconut_match_data_fields(_coconut_match_temp_92, Accept, 'Accept', 0)  #480 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #480 (line in Coconut source)
                        if not _coconut_match_kwargs:  #480 (line in Coconut source)
                            _coconut_match_check_2 = True  #480 (line in Coconut source)
            if _coconut_match_check_2:  #480 (line in Coconut source)

                return "accept"  #480 (line in Coconut source)

        if not _coconut_match_check_2:  #481 (line in Coconut source)
            if _coconut_match_args_len == 1:  #481 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0]  #481 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, MustFail):  #481 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is MustFail and _coconut.len(_coconut_match_temp_94) == 0 else _coconut_match_data_fields(_coconut_match_temp_94, MustFail, 'MustFail', 0)  #481 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #481 (line in Coconut source)
                        if not _coconut_match_kwargs:  #481 (line in Coconut source)
                            _coconut_match_check_2 = True  #481 (line in Coconut source)
            if _coconut_match_check_2:  #481 (line in Coconut source)

                return "fail"  #481 (line in Coconut source)



        if _coconut_match_check_2 is False:  #476 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _action_info', _coconut_match_args, _coconut_match_kwargs)  #476 (line in Coconut source)




@_coconut_tco  #484 (line in Coconut source)
def checked(t: Tables, expect: int) -> Tables:  #484 (line in Coconut source)
    """
    %expect
    -- an error, unless there are this many shift/reduce conflicts, and no
    --  reduce/reduce ones
    """  #489 (line in Coconut source)
    _coconut_where_found_1 = t.conflicts()  #495 (line in Coconut source)


    if _coconut_where_found_1 == (expect, 0):  #490 (line in Coconut source)
        return t  #490 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #490 (line in Coconut source)
        f"happy: the grammar has {_coconut_where_found_1[0]} shift/reduce and {_coconut_where_found_1[1]} reduce/reduce conflicts"  #491 (line in Coconut source)
        + (f", instead of {expect} and 0" if expect else "")  #492 (line in Coconut source)
        + "".join(["\n" + line for line in _ambiguities(t)]))  #493 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked)  #484 (line in Coconut source)


def _ambiguities(t: Tables) -> T.List[str]:  #498 (line in Coconut source)
    return [f"before {x}: {' or '.join([_option(t, s, x, a) for a in (c.best, *c.others)])}"  #499 (line in Coconut source)
        for s, row in enumerate(t.actions) for x, c in row.items() if c.others]  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ambiguities)  #498 (line in Coconut source)


if TYPE_CHECKING:  #504 (line in Coconut source)
    @_coconut_tco  #504 (line in Coconut source)
    def _option(t: Tables, s: int, x: str, a: Action) -> str:  #504 (line in Coconut source)

        if _coconut.isinstance(a, Reduce):  #506 (line in Coconut source)
            _coconut_case_r_2 = a.rule  #506 (line in Coconut source)
            return repr(t.grammar.productions[_coconut_case_r_2])  #506 (line in Coconut source)
        if _coconut.isinstance(a, Shift):  #507 (line in Coconut source)
            to = a.state  #507 (line in Coconut source)
            return " / ".join(  #507 (line in Coconut source)
                [f"{p.name} -> {' '.join([*p.symbols[:dot - 1], '.', *p.symbols[dot - 1:]])}"  #508 (line in Coconut source)
                for r, dot in t.states[to].items  #509 (line in Coconut source)
                for p in [t.grammar.productions[r],]])  #510 (line in Coconut source)
        return _action_info(a)  #512 (line in Coconut source)


else:  #504 (line in Coconut source)
    @_coconut_tco  #504 (line in Coconut source)
    @_coconut_match_params('3 t, s, x, a', {"t": 'Tables', "s": 'int', "x": 'str', "a": 'Action', "return": 'str'})  #504 (line in Coconut source)
    def _option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #504 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #504 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #504 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #504 (line in Coconut source)
        if not _coconut_match_check_3:  #506 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("t" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[3]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, Reduce):  #506 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_temp_96 if _coconut_type(_coconut_match_temp_96) is Reduce and _coconut.len(_coconut_match_temp_96) == 1 else _coconut_match_data_fields(_coconut_match_temp_96, Reduce, 'Reduce', 1)  #506 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_97[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_3 = True  #506 (line in Coconut source)
            if _coconut_match_check_3:  #506 (line in Coconut source)
                t = _coconut_match_set_name_t  #506 (line in Coconut source)
                r = _coconut_match_set_name_r  #506 (line in Coconut source)

                return repr(t.grammar.productions[r])  #506 (line in Coconut source)

        if not _coconut_match_check_3:  #507 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("t" not in _coconut_match_kwargs):  #507 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_args[0]  #507 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3]  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, Shift):  #507 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Shift and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Shift, 'Shift', 1)  #507 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #507 (line in Coconut source)
                        _coconut_match_set_name_to = _coconut_match_temp_99[0]  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_3 = True  #507 (line in Coconut source)
            if _coconut_match_check_3:  #507 (line in Coconut source)
                t = _coconut_match_set_name_t  #507 (line in Coconut source)
                to = _coconut_match_set_name_to  #507 (line in Coconut source)

                return " / ".join(  #507 (line in Coconut source)
                    [f"{p.name} -> {' '.join([*p.symbols[:dot - 1], '.', *p.symbols[dot - 1:]])}"  #508 (line in Coconut source)
                    for r, dot in t.states[to].items  #509 (line in Coconut source)
                    for p in [t.grammar.productions[r],]])  #510 (line in Coconut source)

        if not _coconut_match_check_3:  #512 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("a" in _coconut_match_kwargs)):  #512 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("a")  #512 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_100  #512 (line in Coconut source)
                if not _coconut_match_kwargs:  #512 (line in Coconut source)
                    _coconut_match_check_3 = True  #512 (line in Coconut source)
            if _coconut_match_check_3:  #512 (line in Coconut source)
                a = _coconut_match_set_name_a  #512 (line in Coconut source)

                return _coconut_tail_call_of(_action_info)(a)  #512 (line in Coconut source)



        if _coconut_match_check_3 is False:  #504 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _option', _coconut_match_args, _coconut_match_kwargs)  #504 (line in Coconut source)




__all__ = [  #515 (line in Coconut source)
    "Action",  #516 (line in Coconut source)
    "Cell",  #517 (line in Coconut source)
    "checked",  #518 (line in Coconut source)
    "genTables",  #519 (line in Coconut source)
    "info",  #520 (line in Coconut source)
    "Item",  #521 (line in Coconut source)
    "lookaheads",  #522 (line in Coconut source)
    "LR0",  #523 (line in Coconut source)
    "Reduce",  #524 (line in Coconut source)
    "Row",  #525 (line in Coconut source)
    "Shift",  #526 (line in Coconut source)
    "start_name",  #527 (line in Coconut source)
    "states_of",  #528 (line in Coconut source)
    "Tables",  #529 (line in Coconut source)
    "unused"]  #530 (line in Coconut source)
