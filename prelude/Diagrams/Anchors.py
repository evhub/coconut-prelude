#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd853b53

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Diagrams/Anchors.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Anchors (the diagrams-contrib package): things with named points,
which are put together so that an anchor of one is on an anchor of the other.

    house = withAnchors([("door", V2(0, -1))], square(2))
    tree = withAnchors([("roots", V2(0, -2))], triangle(1))

    alignAnchor("door", house) <> alignAnchor("roots", tree)
    anchorMany_(house, [("door", "roots", tree)])   # without its anchors
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import mappend  #14 (line in Coconut source)
from prelude.base.classes import mempty  #14 (line in Coconut source)
from prelude.base.deriving import deriving  #15 (line in Coconut source)
from prelude.base.deriving import Enum  #15 (line in Coconut source)
from prelude.base.deriving import Ord  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginBy  #17 (line in Coconut source)
from prelude.Diagrams.Core.HasOrigin import moveOriginTo  #17 (line in Coconut source)
from prelude.Diagrams.Core.Names import Name  #18 (line in Coconut source)
from prelude.Diagrams.Core.Names import toName  #18 (line in Coconut source)
from prelude.Diagrams.Core.Names import _coconut_op_U2e_U3e  #18 (line in Coconut source)
from prelude.Diagrams.Core.Names import _coconut_op_U2e_U3e_U3e  #18 (line in Coconut source)
from prelude.Diagrams.Core.Transform import apply  #19 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #19 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #19 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Vector  #19 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #20 (line in Coconut source)
from prelude.Diagrams.TwoD.Model import showOrigin  #21 (line in Coconut source)
from prelude.Linear.Affine import Point  #22 (line in Coconut source)
from prelude.Linear.V2 import V2  #23 (line in Coconut source)


#: type Anchor = Name
if TYPE_CHECKING:  #27 (line in Coconut source)
    Anchor = _coconut.TypeAliasType("Anchor", 'Name')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Anchor = _coconut_type_alias('Anchor', 'Name', _coconut.globals())  #27 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Anchored(_coconut.typing.Tuple['Maybe[Anchor]', 'T.Mapping[Anchor, Vector]', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('currentAnchor', 'anchors', 'anchoredObj')  #30 (line in Coconut source)
        def __new__(cls,  #30 (line in Coconut source)
            currentAnchor: 'Maybe[Anchor]',  #31 (line in Coconut source)
            anchors: 'T.Mapping[Anchor, Vector]',  #32 (line in Coconut source)
            anchoredObj: '_coconut_typevar_A_0'):  #33 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def currentAnchor(self) -> 'Maybe[Anchor]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def anchors(self) -> 'T.Mapping[Anchor, Vector]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def anchoredObj(self) -> '_coconut_typevar_A_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Anchored(_coconut.NamedTuple("Anchored", [("currentAnchor", 'Maybe[Anchor]'), ("anchors", 'T.Mapping[Anchor, Vector]'), ("anchoredObj", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Anchored(_coconut_data_fields_Anchored[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    data Anchored t = Anchored {_currentAnchor :: Maybe Anchor, _anchors :: Map Anchor (V t (N t)), _anchoredObj :: t}
    -- where currentAnchor is what it's going to be put together at, if it's not the origin
    """  #38 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('currentAnchor', 'anchors', 'anchoredObj')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        currentAnchor: Maybe[Anchor]  #30 (line in Coconut source)
        anchors: T.Mapping[Anchor, Vector]  #30 (line in Coconut source)
        anchoredObj: _coconut_typevar_A_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (currentAnchor, anchors, anchoredObj,) = _coconut.data_field_getters(3)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    def _at(  #40 (line in Coconut source)
        self,  #41 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any],  #42 (line in Coconut source)
        moved: _coconut.typing.Callable[[Vector], Vector]) -> Anchored[_coconut_typevar_A_0]:  #43 (line in Coconut source)
        return Anchored(  #44 (line in Coconut source)
            self.currentAnchor,  #45 (line in Coconut source)
            frozendict({k: moved(v) for k, v in self.anchors.items()}),  #46 (line in Coconut source)
            func(self.anchoredObj))  #47 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __moveOriginTo__(self, p: Point) -> Anchored[_coconut_typevar_A_0]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._at)(_coconut_partial(  #50 (line in Coconut source)
            moveOriginTo, p), (_coconut_complex_partial(_coconut_minus, {1: p.unP}, 2, ())))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __transform__(self, t: Transformation) -> Anchored[_coconut_typevar_A_0]:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._at)(_coconut_partial(  #54 (line in Coconut source)
            transform, t), _coconut_partial(apply, t))  #55 (line in Coconut source)


    def __mappend__(self, other: Anchored[_coconut_typevar_B_0]) -> Anchored[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #58 (line in Coconut source)
        x, y = _aligned(self), _aligned(other)  #59 (line in Coconut source)
        return Anchored(  #60 (line in Coconut source)
            Nothing(),  #61 (line in Coconut source)
            frozendict({**y.anchors, **x.anchors}),  #62 (line in Coconut source)
            mappend(x.anchoredObj, y.anchoredObj))  #63 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def __mempty__() -> Anchored[T.Any]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(noAnchors)(mempty)  #67 (line in Coconut source)


    def __qualify__(self, name: Name) -> Anchored[_coconut_typevar_A_0]:  #69 (line in Coconut source)
        return Anchored(  #69 (line in Coconut source)
            self.currentAnchor.__fmap__(lambda x: (_coconut_op_U2e_U3e)(name, x)),  #70 (line in Coconut source)
            frozendict({(_coconut_op_U2e_U3e)(name, k): v for k, v in self.anchors.items()}), (_coconut_op_U2e_U3e_U3e)(  #71 (line in Coconut source)
            name, self.anchoredObj))  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('currentAnchor', 'anchors', 'anchoredObj'))  #69 (line in Coconut source)

if TYPE_CHECKING:  #76 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    def _aligned(x: Anchored[_coconut_typevar_A_1]) -> Anchored[_coconut_typevar_A_1]:  #76 (line in Coconut source)
        """Moves something's origin to its current anchor, which is used up."""  #76 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        if _coconut.isinstance(x, Anchored) and _coconut.isinstance(x.currentAnchor, Just) and _coconut.bool():  #79 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x.currentAnchor))[0]  #79 (line in Coconut source)
            _coconut_case_x_0 = x  #80 (line in Coconut source)
            return ((moveOriginBy)(getAnchorOffset(name, _coconut_case_x_0), deleteAnchor(name, _coconut_case_x_0)))  #80 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #82 (line in Coconut source)
        return _coconut_case_x_1  #82 (line in Coconut source)


else:  #76 (line in Coconut source)
    @_coconut_tco  #76 (line in Coconut source)
    @_coconut_match_params('0 x')  #76 (line in Coconut source)
    def _aligned(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #76 (line in Coconut source)
        """Moves something's origin to its current anchor, which is used up."""  #76 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #76 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #76 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #76 (line in Coconut source)
        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Anchored):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #79 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Anchored and _coconut.len(_coconut_match_temp_0) == 3 else _coconut_match_data_fields(_coconut_match_temp_0, Anchored, 'Anchored', 3)  #79 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #79 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #79 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_3[0]  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_0 = True  #79 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #79 (line in Coconut source)
                                _coconut_match_check_0 = None  #79 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                name = _coconut_match_set_name_name  #79 (line in Coconut source)

                return _coconut_tail_call_of((moveOriginBy))(getAnchorOffset(name, x), deleteAnchor(name, x))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return x  #82 (line in Coconut source)



        if not _coconut_match_check_0:  #76 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aligned[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #76 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #85 (line in Coconut source)

def noAnchors(x: _coconut_typevar_A_2) -> Anchored[_coconut_typevar_A_2]:  #85 (line in Coconut source)
    """
    noAnchors :: t -> Anchored t
    """  #88 (line in Coconut source)
    return Anchored(Nothing(), frozendict(), x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noAnchors)  #85 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #92 (line in Coconut source)

def withAnchors(anchors: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Vector])], x: _coconut_typevar_A_3) -> Anchored[_coconut_typevar_A_3]:  #92 (line in Coconut source)
    """
    withAnchors :: IsName anchor => [(anchor, V t (N t))] -> t -> Anchored t
    """  #95 (line in Coconut source)
    return Anchored(Nothing(), frozendict({toName(name): v for name, v in anchors}), x)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAnchors)  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def addAnchor(anchor: T.Any, v: Vector, x: Anchored[_coconut_typevar_A_4]) -> Anchored[_coconut_typevar_A_4]:  #99 (line in Coconut source)
    """
    addAnchor :: IsName anchor => anchor -> V t (N t) -> Anchored t -> Anchored t
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(anchors=frozendict({**x.anchors, toName(anchor): v}))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAnchor)  #99 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def deleteAnchor(anchor: T.Any, x: Anchored[_coconut_typevar_A_5]) -> Anchored[_coconut_typevar_A_5]:  #106 (line in Coconut source)
    """
    deleteAnchor :: IsName anchor => anchor -> Anchored t -> Anchored t
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(  #110 (line in Coconut source)
        anchors=frozendict({k: v for k, v in x.anchors.items() if k != toName(anchor)}))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAnchor)  #106 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def getAnchorOffset(anchor: T.Any, x: Anchored[T.Any]) -> Vector:  #115 (line in Coconut source)
    """
    getAnchorOffset :: IsName a => a -> Anchored t -> V t (N t)
    -- where an anchor is from the origin, or nowhere else if there isn't one
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(x.anchors.get)(toName(anchor), V2(0, 0))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAnchorOffset)  #115 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def alignAnchor(anchor: T.Any, x: Anchored[_coconut_typevar_A_6]) -> Anchored[_coconut_typevar_A_6]:  #123 (line in Coconut source)
    """
    alignAnchor :: IsName a => a -> Anchored t -> Anchored t
    -- what to put it together at next
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(currentAnchor=Just(toName(anchor)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignAnchor)  #123 (line in Coconut source)


def hasAnchor(anchor: T.Any, x: Anchored[T.Any]) -> bool:  #131 (line in Coconut source)
    """
    hasAnchor :: IsName a => a -> Anchored t -> Bool
    """  #134 (line in Coconut source)
    return toName(anchor) in x.anchors  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasAnchor)  #131 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #138 (line in Coconut source)

def unanchor(x: Anchored[_coconut_typevar_A_7]) -> _coconut_typevar_A_7:  #138 (line in Coconut source)
    """
    unanchor :: Anchored t -> t
    """  #141 (line in Coconut source)
    return x.anchoredObj  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unanchor)  #138 (line in Coconut source)


@deriving(Ord, Enum)  #145 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('PositionalAnchor'))  #146 (line in Coconut source)
class _coconut_union_PositionalAnchor(_coconut.union_base):  #146 (line in Coconut source)
    """
    data PositionalAnchor = AnchorL | AnchorTL | AnchorT | AnchorTR | AnchorR | AnchorBR | AnchorB | AnchorBL
    -- names for anchors on each side of something
    """  #150 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AnchorL], _coconut.typing.Type[AnchorTL], _coconut.typing.Type[AnchorT], _coconut.typing.Type[AnchorTR], _coconut.typing.Type[AnchorR], _coconut.typing.Type[AnchorBR], _coconut.typing.Type[AnchorB], _coconut.typing.Type[AnchorBL]], ...]]'  #146 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_PositionalAnchor]]'  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        _coconut_union_variants = ('AnchorL', 'AnchorTL', 'AnchorT', 'AnchorTR', 'AnchorR', 'AnchorBR', 'AnchorB', 'AnchorBL')  #146 (line in Coconut source)
class AnchorL(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorL", ()), _coconut.union_variant):  #151 (line in Coconut source)
    __slots__ = ()  #151 (line in Coconut source)
    _coconut_is_data = True  #151 (line in Coconut source)
    __match_args__ = ()  #151 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #151 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #151 (line in Coconut source)
    def __eq__(self, other):  #151 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #151 (line in Coconut source)
    def __hash__(self):  #151 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #151 (line in Coconut source)
    if not TYPE_CHECKING:  #151 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #151 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #151 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #151 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #151 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #151 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #151 (line in Coconut source)

class AnchorTL(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorTL", ()), _coconut.union_variant):  #152 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ()  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

class AnchorT(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorT", ()), _coconut.union_variant):  #153 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ()  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)

class AnchorTR(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorTR", ()), _coconut.union_variant):  #154 (line in Coconut source)
    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ()  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)

class AnchorR(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorR", ()), _coconut.union_variant):  #155 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ()  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

class AnchorBR(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorBR", ()), _coconut.union_variant):  #156 (line in Coconut source)
    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ()  #156 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)

class AnchorB(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorB", ()), _coconut.union_variant):  #157 (line in Coconut source)
    __slots__ = ()  #157 (line in Coconut source)
    _coconut_is_data = True  #157 (line in Coconut source)
    __match_args__ = ()  #157 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #157 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #157 (line in Coconut source)
    def __eq__(self, other):  #157 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #157 (line in Coconut source)
    def __hash__(self):  #157 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #157 (line in Coconut source)
    if not TYPE_CHECKING:  #157 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #157 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #157 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #157 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #157 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #157 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #157 (line in Coconut source)

class AnchorBL(_coconut_union_PositionalAnchor, _coconut.collections.namedtuple("AnchorBL", ()), _coconut.union_variant):  #158 (line in Coconut source)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ()  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)



if TYPE_CHECKING:  #146 (line in Coconut source)
    PositionalAnchor: _coconut.typing.TypeAlias = AnchorL | AnchorTL | AnchorT | AnchorTR | AnchorR | AnchorBR | AnchorB | AnchorBL  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    _coconut_union_PositionalAnchor.__union_variants__ = (AnchorL, AnchorTL, AnchorT, AnchorTR, AnchorR, AnchorBR, AnchorB, AnchorBL)  #146 (line in Coconut source)
    _coconut_union_PositionalAnchor.__union__ = _coconut_union_PositionalAnchor  #146 (line in Coconut source)
    PositionalAnchor = _coconut_union_PositionalAnchor  #146 (line in Coconut source)

_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def rotateAnchors(order: _coconut.typing.Iterable[T.Any], n: int, x: Anchored[_coconut_typevar_A_8]) -> Anchored[_coconut_typevar_A_8]:  #161 (line in Coconut source)
    """
    rotateAnchors :: IsName anchor => [anchor] -> Int -> Anchored t -> Anchored t
    -- gives each anchor the place of the one that's n before it, among those of
    --  order that there are
    """  #166 (line in Coconut source)
    there = [name for name in map(toName, order) if name in x.anchors]  #167 (line in Coconut source)
    k = -n % len(there) if there else 0  #168 (line in Coconut source)
    return _coconut_tail_call_of(x._replace)(  #169 (line in Coconut source)
        anchors=frozendict({  #170 (line in Coconut source)
            **x.anchors, **{  #171 (line in Coconut source)
                name: x.anchors[old] for name, old in zip(there[k:] + there[:k], there)}}))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateAnchors)  #161 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def rotatePosAnchors(n: int, x: Anchored[_coconut_typevar_A_9]) -> Anchored[_coconut_typevar_A_9]:  #179 (line in Coconut source)
    """
    rotatePosAnchors :: Int -> Anchored t -> Anchored t
    -- turns something's PositionalAnchors, for when it's been turned itself
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(rotateAnchors)([  #184 (line in Coconut source)
            AnchorL(),  #186 (line in Coconut source)
            AnchorTL(),  #187 (line in Coconut source)
            AnchorT(),  #188 (line in Coconut source)
            AnchorTR(),  #189 (line in Coconut source)
            AnchorR(),  #190 (line in Coconut source)
            AnchorBR(),  #191 (line in Coconut source)
            AnchorB(),  #192 (line in Coconut source)
            AnchorBL()],  #193 (line in Coconut source)
        n,  #195 (line in Coconut source)
        x)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotatePosAnchors)  #179 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #200 (line in Coconut source)

def anchorMany(  #200 (line in Coconut source)
    base: Anchored[_coconut_typevar_A_10],  #201 (line in Coconut source)
    others: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, Anchored[_coconut_typevar_A_10]])]  #202 (line in Coconut source)
    ) -> Anchored[_coconut_typevar_A_10]:  #203 (line in Coconut source)
    """
    anchorMany :: (IsName anchor) => Anchored t -> [(anchor, anchor, Anchored t)] -> Anchored t
    -- puts things on base one after the other, given an anchor of what's there
    --  by then, and one of the next
    """  #208 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_lambda_0 = (lambda done, _coconut_lambda_arg_1: ([(alignAnchor(there, done).__mappend__(  #211 (line in Coconut source)
                    alignAnchor(here, x))) for  #212 (line in Coconut source)
                [there, here, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #211 (line in Coconut source)
    else:  #209 (line in Coconut source)
        @_coconut_tco  #209 (line in Coconut source)
        @_coconut_match_params('2 done, _coconut_match_arg_1')  #209 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_set_name_done = _coconut.unmatched  #209 (line in Coconut source)
                _coconut_match_set_name_there = _coconut.unmatched  #209 (line in Coconut source)
                _coconut_match_set_name_here = _coconut.unmatched  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #209 (line in Coconut source)
                done = _coconut.unmatched  #211 (line in Coconut source)
                there = _coconut.unmatched  #211 (line in Coconut source)
                here = _coconut.unmatched  #211 (line in Coconut source)
                x = _coconut.unmatched  #211 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs)):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (done, (there, here, x))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_match_args[0]  #209 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[1]  #209 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (done, (there, here, x))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            _coconut_match_set_name_there = _coconut_match_temp_5[0]  #209 (line in Coconut source)
            _coconut_match_set_name_here = _coconut_match_temp_5[1]  #209 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[2]  #209 (line in Coconut source)
            if _coconut_match_kwargs:  #209 (line in Coconut source)
                raise _coconut_FunctionMatchError('def (done, (there, here, x))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
            done = _coconut_match_set_name_done  #209 (line in Coconut source)
            there = _coconut_match_set_name_there  #209 (line in Coconut source)
            here = _coconut_match_set_name_here  #209 (line in Coconut source)
            x = _coconut_match_set_name_x  #209 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #209 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (done, (there, here, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
            return _coconut_tail_call_of(alignAnchor(there, done).__mappend__)(  #211 (line in Coconut source)
                        alignAnchor(here, x))  #212 (line in Coconut source)

    return reduce((  #209 (line in Coconut source)
            ((lambda done, _coconut_lambda_arg_1: ([(alignAnchor(there, done).__mappend__(  #211 (line in Coconut source)
                alignAnchor(here, x))) for  #212 (line in Coconut source)
            [there, here, x] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #211 (line in Coconut source)
        others,  #215 (line in Coconut source)
        base)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anchorMany)  #200 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def anchorMany_(base: Anchored[_coconut_typevar_A_11], others: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any, Anchored[_coconut_typevar_A_11]])]) -> _coconut_typevar_A_11:  #220 (line in Coconut source)
    """
    anchorMany_ :: (IsName anchor) => Anchored c -> [(anchor, anchor, Anchored c)] -> c
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(unanchor)(anchorMany(base, others))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anchorMany_)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def showAnchor(anchor: T.Any, x: Anchored[QDiagram]) -> Anchored[QDiagram]:  #227 (line in Coconut source)
    """
    showAnchor
        :: IsName a
        => a -> Anchored (QDiagram b V2 n m) -> Anchored (QDiagram b V2 n m)
    -- draws a dot where an anchor is
    """  #233 (line in Coconut source)
    _coconut_where_v_0 = getAnchorOffset(anchor, x)  #240 (line in Coconut source)


    return _coconut_tail_call_of(x._replace)(  #234 (line in Coconut source)
        anchoredObj=  #235 (line in Coconut source)
        (moveOriginBy)(  #236 (line in Coconut source)
        -_coconut_where_v_0, (showOrigin)(  #237 (line in Coconut source)
        (moveOriginBy)(  #238 (line in Coconut source)
        _coconut_where_v_0, x.anchoredObj))))  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(showAnchor)  #227 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def showAnchor_(anchor: T.Any, x: Anchored[QDiagram]) -> QDiagram:  #243 (line in Coconut source)
    """
    showAnchor_ :: IsName a => a -> Anchored (QDiagram b V2 n m) -> QDiagram b V2 n m
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(unanchor)(showAnchor(anchor, x))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showAnchor_)  #243 (line in Coconut source)


__all__ = [  #250 (line in Coconut source)
    "addAnchor",  #251 (line in Coconut source)
    "alignAnchor",  #252 (line in Coconut source)
    "Anchor",  #253 (line in Coconut source)
    "AnchorB",  #254 (line in Coconut source)
    "AnchorBL",  #255 (line in Coconut source)
    "AnchorBR",  #256 (line in Coconut source)
    "Anchored",  #257 (line in Coconut source)
    "AnchorL",  #258 (line in Coconut source)
    "anchorMany",  #259 (line in Coconut source)
    "anchorMany_",  #260 (line in Coconut source)
    "AnchorR",  #261 (line in Coconut source)
    "AnchorT",  #262 (line in Coconut source)
    "AnchorTL",  #263 (line in Coconut source)
    "AnchorTR",  #264 (line in Coconut source)
    "deleteAnchor",  #265 (line in Coconut source)
    "getAnchorOffset",  #266 (line in Coconut source)
    "hasAnchor",  #267 (line in Coconut source)
    "noAnchors",  #268 (line in Coconut source)
    "PositionalAnchor",  #269 (line in Coconut source)
    "rotateAnchors",  #270 (line in Coconut source)
    "rotatePosAnchors",  #271 (line in Coconut source)
    "showAnchor",  #272 (line in Coconut source)
    "showAnchor_",  #273 (line in Coconut source)
    "unanchor",  #274 (line in Coconut source)
    "withAnchors"]  #275 (line in Coconut source)
