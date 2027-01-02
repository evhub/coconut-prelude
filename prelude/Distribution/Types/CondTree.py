#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78c9c405

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/CondTree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.CondTree: something with parts that depend on conditions,
as the sections of .cabal files have them.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Data.Maybe import catMaybes  #8 (line in Coconut source)
from prelude.Distribution.Types.Condition import CNot  #9 (line in Coconut source)
from prelude.Distribution.Types.Condition import Condition  #9 (line in Coconut source)
from prelude.Distribution.Types.Condition import Lit  #9 (line in Coconut source)
from prelude.Distribution.Types.Condition import cAnd  #9 (line in Coconut source)
from prelude.Distribution.Types.Condition import cOr  #9 (line in Coconut source)
from prelude.Distribution.Types.Condition import simplifyCondition  #9 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.deriving import Foldable  #18 (line in Coconut source)
from prelude.base.deriving import Traversable  #18 (line in Coconut source)
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.foldable import traverse  #19 (line in Coconut source)
from prelude.base.types import Either  #20 (line in Coconut source)
from prelude.base.types import Just  #20 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import maybe  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)

_NONE: T.Any = []  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_CondBranch(_coconut.typing.Tuple['Condition[_coconut_typevar_V_0]', 'CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]', 'Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('condBranchCondition', 'condBranchIfTrue', 'condBranchIfFalse')  #26 (line in Coconut source)
        def __new__(cls,  #26 (line in Coconut source)
            condBranchCondition: 'Condition[_coconut_typevar_V_0]',  #27 (line in Coconut source)
            condBranchIfTrue: 'CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]',  #28 (line in Coconut source)
            condBranchIfFalse: 'Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def condBranchCondition(self) -> 'Condition[_coconut_typevar_V_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def condBranchIfTrue(self) -> 'CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def condBranchIfFalse(self) -> 'Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_CondBranch(_coconut.NamedTuple("CondBranch", [("condBranchCondition", 'Condition[_coconut_typevar_V_0]'), ("condBranchIfTrue", 'CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]'), ("condBranchIfFalse", 'Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
@deriving(Foldable, Traversable)  #25 (line in Coconut source)
class CondBranch(_coconut_data_fields_CondBranch[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data CondBranch v a = CondBranch
        { condBranchCondition :: Condition v, condBranchIfTrue :: CondTree v a
        , condBranchIfFalse :: Maybe (CondTree v a) }
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #36 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('condBranchCondition', 'condBranchIfTrue', 'condBranchIfFalse')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        condBranchCondition: Condition[_coconut_typevar_V_0]  #26 (line in Coconut source)
        condBranchIfTrue: CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]  #26 (line in Coconut source)
        condBranchIfFalse: Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condBranchCondition, condBranchIfTrue, condBranchIfFalse,) = _coconut.data_field_getters(3)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls,  #26 (line in Coconut source)
        condBranchCondition: Condition[_coconut_typevar_V_0],  #27 (line in Coconut source)
        condBranchIfTrue: CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0],  #28 (line in Coconut source)
        condBranchIfFalse: Maybe[CondTree[_coconut_typevar_V_0, _coconut_typevar_A_0]]=nothing):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (condBranchCondition, condBranchIfTrue, condBranchIfFalse))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #26 (line in Coconut source)
        _field_defaults = {"condBranchIfFalse": __new__.__defaults__[0]}  #26 (line in Coconut source)
    __record_syntax__ = True  #38 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> CondBranch[_coconut_typevar_V_0, _coconut_typevar_B_0]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(CondBranch)(  #41 (line in Coconut source)
            self.condBranchCondition,  #42 (line in Coconut source)
            self.condBranchIfTrue.__fmap__(func),  #43 (line in Coconut source)
            self.condBranchIfFalse.__fmap__(_coconut.operator.methodcaller("__fmap__", func)))  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condBranchCondition', 'condBranchIfTrue', 'condBranchIfFalse'))  #41 (line in Coconut source)

_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_CondTree(_coconut.typing.Tuple['_coconut_typevar_A_1', '_coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_A_1]):  #49 (line in Coconut source)
        __match_args__ = ('condTreeData', 'condTreeComponents')  #49 (line in Coconut source)
        def __new__(cls, condTreeData: '_coconut_typevar_A_1', condTreeComponents: '_coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def condTreeData(self) -> '_coconut_typevar_A_1':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def condTreeComponents(self) -> '_coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_CondTree(_coconut.NamedTuple("CondTree", [("condTreeData", '_coconut_typevar_A_1'), ("condTreeComponents", '_coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_A_1]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
@deriving(Foldable, Traversable)  #48 (line in Coconut source)
class CondTree(_coconut_data_fields_CondTree[_coconut_typevar_V_1, _coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_V_1, _coconut_typevar_A_1]):  #49 (line in Coconut source)
    """
    data CondTree v a = CondNode
        {condTreeData :: a, condTreeComponents :: [CondBranch v a]}
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #54 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('condTreeData', 'condTreeComponents')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        condTreeData: _coconut_typevar_A_1  #49 (line in Coconut source)
        condTreeComponents: _coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condTreeData, condTreeComponents,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls, condTreeData: _coconut_typevar_A_1, condTreeComponents: _coconut.typing.Sequence[CondBranch[_coconut_typevar_V_1, _coconut_typevar_A_1]]=_NONE):  #49 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (condTreeData, condTreeComponents))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #49 (line in Coconut source)
        _field_defaults = {"condTreeComponents": __new__.__defaults__[0]}  #49 (line in Coconut source)
    __record_syntax__ = True  #56 (line in Coconut source)

    @_coconut_tco  #58 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> CondTree[_coconut_typevar_V_1, _coconut_typevar_B_1]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(CondTree)(  #59 (line in Coconut source)
            func(self.condTreeData), [b.__fmap__(func) for b in self.condTreeComponents])  #60 (line in Coconut source)


    def __mappend__(self, other: CondTree[_coconut_typevar_W_0, _coconut_typevar_B_2]) -> CondTree[_coconut.Union[_coconut_typevar_V_1, _coconut_typevar_W_0], _coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_2]]:  #63 (line in Coconut source)
        return T.cast(  #64 (line in Coconut source)
            T.Any,  #65 (line in Coconut source)
            CondTree(  #66 (line in Coconut source)
                mappend(self.condTreeData, other.condTreeData),  #67 (line in Coconut source)
                [*self.condTreeComponents, *other.condTreeComponents]))  #68 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __mempty__() -> CondTree[T.Any, T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(CondTree)(T.cast(T.Any, mempty))  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condTreeData', 'condTreeComponents'))  #73 (line in Coconut source)

_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def condIfThen(condition: Condition[_coconut_typevar_V_2], tree: CondTree[_coconut_typevar_V_2, _coconut_typevar_A_2]) -> CondBranch[_coconut_typevar_V_2, _coconut_typevar_A_2]:  #76 (line in Coconut source)
    """
    condIfThen :: Condition v -> CondTree v a -> CondBranch v a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(CondBranch)(condition, tree)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condIfThen)  #76 (line in Coconut source)


_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #90 (line in Coconut source)
def condIfThenElse(  #83 (line in Coconut source)
    condition: Condition[_coconut_typevar_V_3],  #84 (line in Coconut source)
    yes: CondTree[_coconut_typevar_V_3, _coconut_typevar_A_3],  #85 (line in Coconut source)
    no: CondTree[_coconut_typevar_V_3, _coconut_typevar_A_3]  #86 (line in Coconut source)
    ) -> CondBranch[_coconut_typevar_V_3, _coconut_typevar_A_3]:  #87 (line in Coconut source)
    """
    condIfThenElse :: Condition v -> CondTree v a -> CondTree v a -> CondBranch v a
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(CondBranch)(condition, yes, Just(no))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(condIfThenElse)  #83 (line in Coconut source)


_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #94 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def mapCondTree(  #94 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_3],  #95 (line in Coconut source)
    on_condition: _coconut.typing.Callable[[Condition[_coconut_typevar_V_4]], Condition[_coconut_typevar_W_1]],  #96 (line in Coconut source)
    tree: CondTree[_coconut_typevar_V_4, _coconut_typevar_A_4]  #97 (line in Coconut source)
    ) -> CondTree[_coconut_typevar_W_1, _coconut_typevar_B_3]:  #98 (line in Coconut source)
    """
    mapCondTree :: (a -> b) -> (Condition v -> Condition w) -> CondTree v a -> CondTree w b
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(CondTree)(  #102 (line in Coconut source)
        func(tree.condTreeData), [  #103 (line in Coconut source)
            CondBranch(  #105 (line in Coconut source)
                on_condition(branch.condBranchCondition),  #106 (line in Coconut source)
                mapCondTree(func, on_condition, branch.condBranchIfTrue),  #107 (line in Coconut source)
                branch.condBranchIfFalse.__fmap__(_coconut_partial(mapCondTree, func, on_condition)))  #108 (line in Coconut source)
            for branch in tree.condTreeComponents])  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapCondTree)  #94 (line in Coconut source)


_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def mapTreeConds(  #115 (line in Coconut source)
    func: _coconut.typing.Callable[[Condition[_coconut_typevar_V_5]], Condition[_coconut_typevar_W_2]],  #116 (line in Coconut source)
    tree: CondTree[_coconut_typevar_V_5, _coconut_typevar_A_5]  #117 (line in Coconut source)
    ) -> CondTree[_coconut_typevar_W_2, _coconut_typevar_A_5]:  #118 (line in Coconut source)
    """
    mapTreeConds :: (Condition v -> Condition w) -> CondTree v a -> CondTree w a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(mapCondTree)(lambda x: x, func, tree)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTreeConds)  #115 (line in Coconut source)


_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #128 (line in Coconut source)
def mapTreeData(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_4], tree: CondTree[_coconut_typevar_V_6, _coconut_typevar_A_6]) -> CondTree[_coconut_typevar_V_6, _coconut_typevar_B_4]:  #125 (line in Coconut source)
    """
    mapTreeData :: (a -> b) -> CondTree v a -> CondTree v b
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(tree.__fmap__)(func)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapTreeData)  #125 (line in Coconut source)


_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #132 (line in Coconut source)

def traverseCondTreeV(  #132 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_7], T.Any],  #133 (line in Coconut source)
    tree: CondTree[_coconut_typevar_V_7, _coconut_typevar_A_7]  #134 (line in Coconut source)
    ) -> T.Any:  #135 (line in Coconut source)
    """
    traverseCondTreeV :: Applicative f => (v -> f w) -> CondTree v a -> f (CondTree w a)
    -- with the variables; traverse goes over the data
    """  #139 (line in Coconut source)
    return (fmap)(  #140 (line in Coconut source)
        lambda branches: CondTree(tree.condTreeData, branches),  #141 (line in Coconut source)
        traverse(_coconut_partial(traverseCondBranchV, func), tree.condTreeComponents))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseCondTreeV)  #132 (line in Coconut source)


_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #145 (line in Coconut source)

def traverseCondBranchV(  #145 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_8], T.Any],  #146 (line in Coconut source)
    branch: CondBranch[_coconut_typevar_V_8, _coconut_typevar_A_8]  #147 (line in Coconut source)
    ) -> T.Any:  #148 (line in Coconut source)
    """
    traverseCondBranchV :: Applicative f => (v -> f w) -> CondBranch v a -> f (CondBranch w a)
    """  #151 (line in Coconut source)
    return (fmap)(lambda parts: T.cast(T.Any, CondBranch)(*parts), traverse(  #152 (line in Coconut source)
        call, [  #153 (line in Coconut source)
            lambda: traverse(func, branch.condBranchCondition),  #155 (line in Coconut source)
            lambda: traverseCondTreeV(func, branch.condBranchIfTrue),  #156 (line in Coconut source)
            lambda: traverse(_coconut_partial(traverseCondTreeV, func), branch.condBranchIfFalse)]))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseCondBranchV)  #145 (line in Coconut source)


_coconut_typevar_V_9 = _coconut.typing.TypeVar("_coconut_typevar_V_9", infer_variance=True)  #162 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def extractCondition(pred: _coconut.typing.Callable[[_coconut_typevar_A_9], bool], tree: CondTree[_coconut_typevar_V_9, _coconut_typevar_A_9]) -> Condition[_coconut_typevar_V_9]:  #162 (line in Coconut source)
    """
    extractCondition :: Eq v => (a -> Bool) -> CondTree v a -> Condition v
    -- when everything that applies satisfies a predicate
    """  #166 (line in Coconut source)
    if pred(tree.condTreeData):  #173 (line in Coconut source)
        return reduce(  #168 (line in Coconut source)
                lambda rest, branch: cAnd(_branch_condition(pred, branch), rest),  #169 (line in Coconut source)
                reversed(tree.condTreeComponents),  #170 (line in Coconut source)
                T.cast(Condition[_coconut_typevar_V_9], Lit(True)))  #171 (line in Coconut source)
    return _coconut_tail_call_of(Lit)(False)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractCondition)  #162 (line in Coconut source)


_coconut_typevar_V_10 = _coconut.typing.TypeVar("_coconut_typevar_V_10", infer_variance=True)  #178 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def _branch_condition(pred: _coconut.typing.Callable[[_coconut_typevar_A_10], bool], branch: CondBranch[_coconut_typevar_V_10, _coconut_typevar_A_10]) -> Condition[_coconut_typevar_V_10]:  #178 (line in Coconut source)
    _coconut_where_condition_0 = branch.condBranchCondition  #186 (line in Coconut source)


    return _coconut_tail_call_of(cOr)(  #179 (line in Coconut source)
        cAnd(_coconut_where_condition_0, extractCondition(pred, branch.condBranchIfTrue)),  #180 (line in Coconut source)
        cAnd(  #181 (line in Coconut source)
            CNot(_coconut_where_condition_0),  #182 (line in Coconut source)
            maybe(Lit(True), _coconut_partial(extractCondition, pred), branch.condBranchIfFalse)))  #183 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_branch_condition)  #178 (line in Coconut source)


_coconut_typevar_V_11 = _coconut.typing.TypeVar("_coconut_typevar_V_11", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #189 (line in Coconut source)

def simplifyCondTree(known: _coconut.typing.Callable[[_coconut_typevar_V_11], Either[_coconut_typevar_V_11, bool]], tree: CondTree[_coconut_typevar_V_11, _coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #189 (line in Coconut source)
    """
    simplifyCondTree :: Semigroup a => (v -> Either v Bool) -> CondTree v a -> a
    -- everything that applies, if all of the variables are known
    """  #193 (line in Coconut source)
    return reduce(  #194 (line in Coconut source)
        mappend,  #195 (line in Coconut source)
        catMaybes(  #196 (line in Coconut source)
            (simplifyCondBranch(known, branch) for branch in tree.condTreeComponents)),  #197 (line in Coconut source)
        tree.condTreeData)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyCondTree)  #189 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    _coconut_typevar_V_12 = _coconut.typing.TypeVar("_coconut_typevar_V_12", infer_variance=True)  #203 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _chosen(condition: Condition[_coconut_typevar_V_12], branch: CondBranch[_coconut_typevar_V_12, _coconut_typevar_A_12]) -> Maybe[CondTree[_coconut_typevar_V_12, _coconut_typevar_A_12]]:  #203 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        if _coconut.isinstance(condition, Lit):  #205 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Lit)(condition))[0]  #205 (line in Coconut source)
            return (Just(branch.condBranchIfTrue) if x else branch.condBranchIfFalse)  #206 (line in Coconut source)
        return nothing  #208 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('1 condition, branch')  #203 (line in Coconut source)
    def _chosen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_0:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("branch" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #205 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("branch")  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Lit if TYPE_CHECKING or _coconut_type(Lit) is _coconut_type else _coconut_checkable(Lit)):  #205 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Lit, 'Lit', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    _coconut_match_set_name_branch = _coconut_match_temp_1  #205 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_0 = True  #205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #205 (line in Coconut source)
                        _coconut_match_check_0 = None  #205 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Lit, 'Lit', 1, ())  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  #205 (line in Coconut source)
                branch = _coconut_match_set_name_branch  #205 (line in Coconut source)

                if x:  #206 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(branch.condBranchIfTrue)  #206 (line in Coconut source)
                return branch.condBranchIfFalse  #206 (line in Coconut source)

        if not _coconut_match_check_0:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 2:  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_0 = True  #208 (line in Coconut source)
            if _coconut_match_check_0:  #208 (line in Coconut source)

                return nothing  #208 (line in Coconut source)



        if not _coconut_match_check_0:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chosen[V, A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #203 (line in Coconut source)




_coconut_typevar_V_13 = _coconut.typing.TypeVar("_coconut_typevar_V_13", infer_variance=True)  #211 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def simplifyCondBranch(  #211 (line in Coconut source)
    known: _coconut.typing.Callable[[_coconut_typevar_V_13], Either[_coconut_typevar_V_13, bool]],  #212 (line in Coconut source)
    branch: CondBranch[_coconut_typevar_V_13, _coconut_typevar_A_13]  #213 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_A_13]:  #214 (line in Coconut source)
    """
    simplifyCondBranch :: Semigroup a => (v -> Either v Bool) -> CondBranch v a -> Maybe a
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(_chosen(simplifyCondition(branch.condBranchCondition, known)[0], branch).__fmap__)(_coconut_partial(  #218 (line in Coconut source)
        simplifyCondTree, known))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyCondBranch)  #211 (line in Coconut source)


_coconut_typevar_V_14 = _coconut.typing.TypeVar("_coconut_typevar_V_14", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #223 (line in Coconut source)

def ignoreConditions(tree: CondTree[_coconut_typevar_V_14, _coconut_typevar_A_14]) -> _coconut_typevar_A_14:  #223 (line in Coconut source)
    """
    ignoreConditions :: Semigroup a => CondTree v a -> a
    -- everything, whether it applies or not
    """  #227 (line in Coconut source)
    return reduce(  #228 (line in Coconut source)
        mappend, [  #229 (line in Coconut source)
            ignoreConditions(part)  #231 (line in Coconut source)
            for branch in tree.condTreeComponents  #232 (line in Coconut source)
            for part in [branch.condBranchIfTrue, *branch.condBranchIfFalse]],  #233 (line in Coconut source)
        tree.condTreeData)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreConditions)  #223 (line in Coconut source)


_coconut_typevar_V_15 = _coconut.typing.TypeVar("_coconut_typevar_V_15", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #239 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def foldCondTree(  #239 (line in Coconut source)
    empty: _coconut_typevar_B_5,  #240 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_15], _coconut_typevar_B_5],  #241 (line in Coconut source)
    inclusive: _coconut.typing.Callable[[_coconut_typevar_B_5, _coconut_typevar_B_5], _coconut_typevar_B_5],  #242 (line in Coconut source)
    exclusive: _coconut.typing.Callable[[_coconut_typevar_B_5, _coconut_typevar_B_5], _coconut_typevar_B_5],  #243 (line in Coconut source)
    tree: CondTree[_coconut_typevar_V_15, _coconut_typevar_A_15]) -> _coconut_typevar_B_5:  #244 (line in Coconut source)
    """
    foldCondTree :: b -> (a -> b) -> (b -> b -> b) -> (b -> b -> b) -> CondTree v a -> b
    -- joins what can apply together, and what can't, in different ways
    """  #249 (line in Coconut source)
    _coconut_where_go_0 = _coconut_partial(foldCondTree, empty, func, inclusive, exclusive)  #253 (line in Coconut source)
    _coconut_where_add_0 = lambda acc, branch: inclusive(  #254 (line in Coconut source)
        acc,  #255 (line in Coconut source)
        maybe(  #256 (line in Coconut source)
            _coconut_where_go_0(branch.condBranchIfTrue),  #257 (line in Coconut source)
            lambda other: exclusive(_coconut_where_go_0(branch.condBranchIfTrue), _coconut_where_go_0(other)),  #258 (line in Coconut source)
            branch.condBranchIfFalse))  #259 (line in Coconut source)


    return _coconut_tail_call_of(inclusive)(  #250 (line in Coconut source)
        func(tree.condTreeData), reduce(_coconut_where_add_0, tree.condTreeComponents, empty))  #251 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldCondTree)  #239 (line in Coconut source)


__all__ = [  #264 (line in Coconut source)
    "CondBranch",  #265 (line in Coconut source)
    "condIfThen",  #266 (line in Coconut source)
    "condIfThenElse",  #267 (line in Coconut source)
    "CondTree",  #268 (line in Coconut source)
    "extractCondition",  #269 (line in Coconut source)
    "foldCondTree",  #270 (line in Coconut source)
    "ignoreConditions",  #271 (line in Coconut source)
    "mapCondTree",  #272 (line in Coconut source)
    "mapTreeConds",  #273 (line in Coconut source)
    "mapTreeData",  #274 (line in Coconut source)
    "simplifyCondBranch",  #275 (line in Coconut source)
    "simplifyCondTree",  #276 (line in Coconut source)
    "traverseCondBranchV",  #277 (line in Coconut source)
    "traverseCondTreeV"]  #278 (line in Coconut source)
