#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfb5bd99

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Geometry/Transformation.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Geometry.Transformation: moving, scaling, and turning things made from points.

    translateBy(Vector2(1, 2), Point2(2, 3))
    # Point2(3, 5)
    scaleBy(Vector2(2, -1), ClosedLineSegment(Point2(1, 1), Point2(2, 3)))
    # ClosedLineSegment(Point2(2, -1), Point2(4, -3))

One of a number of dimensions that nothing says is for two, if it isn't told otherwise:
uniformScaling(2, 3) is for three.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.num import cos  #16 (line in Coconut source)
from prelude.base.num import sin  #16 (line in Coconut source)
from prelude.Data.Ext import coreOf  #17 (line in Coconut source)
from prelude.Data.Geometry.Matrix import Matrix  #18 (line in Coconut source)
from prelude.Data.Geometry.Matrix import identityMatrix  #18 (line in Coconut source)
from prelude.Data.Geometry.Matrix import inverse_  #18 (line in Coconut source)
from prelude.Data.Geometry.Matrix import mult  #18 (line in Coconut source)
from prelude.Data.Geometry.Matrix import multM  #18 (line in Coconut source)
from prelude.Data.Geometry.Point import pmap  #19 (line in Coconut source)
from prelude.Data.Geometry.Point import point  #19 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #20 (line in Coconut source)
from prelude.Data.Geometry.Vector import vectorFromList  #20 (line in Coconut source)
from prelude.Linear.Internal import Vector  #21 (line in Coconut source)




class Transformation(_coconut.NamedTuple("Transformation", [("transformationMatrix", 'Matrix')])):  #27 (line in Coconut source)
    """
    newtype Transformation d r = Transformation { _transformationMatrix :: Matrix (d + 1) (d + 1) r }
    -- their monoid is |.|, which does the one on the right first
    """  #31 (line in Coconut source)

    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('transformationMatrix',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        transformationMatrix: Matrix  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (transformationMatrix,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    @_coconut_tco  #33 (line in Coconut source)
    def __mappend__(self, other: Transformation) -> Transformation:  #33 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U7c_U2e_U7c))(self, other)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __mempty__(self) -> Transformation:  #35 (line in Coconut source)
        return _coconut_tail_call_of(identity)(  #35 (line in Coconut source)
            len(self.transformationMatrix.rows) - 1)  #36 (line in Coconut source)


    @_coconut_tco  #39 (line in Coconut source)
    def __call__(self, x: T.Any) -> T.Any:  #39 (line in Coconut source)
        return _coconut_tail_call_of(transformBy)(self, x)  #39 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('transformationMatrix',))  #39 (line in Coconut source)

def _coconut_op_U7c_U2e_U7c(f: Transformation, g: Transformation) -> Transformation:  #42 (line in Coconut source)
    """
    (|.|) :: (Num r, Arity (d + 1)) => Transformation d r -> Transformation d r -> Transformation d r
    -- g, and then f
    """  #46 (line in Coconut source)
    return Transformation(multM(f.transformationMatrix, g.transformationMatrix))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U2e_U7c)  #42 (line in Coconut source)


def identity(dimensions: int=2) -> Transformation:  #50 (line in Coconut source)
    """
    identity :: (Num r, Arity (d + 1)) => Transformation d r
    """  #53 (line in Coconut source)
    return Transformation(identityMatrix(dimensions + 1))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identity)  #50 (line in Coconut source)


def inverseOf(f: Transformation) -> Transformation:  #57 (line in Coconut source)
    """
    inverseOf :: (Fractional r, Invertible (d + 1) r) => Transformation d r -> Transformation d r
    """  #60 (line in Coconut source)
    return Transformation(inverse_(f.transformationMatrix))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseOf)  #57 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _onPoint(f: Transformation, p: T.Any) -> T.Any:  #64 (line in Coconut source)

        *xs, w = toList(mult(f.transformationMatrix, [*p._coords(), 1]))  #67 (line in Coconut source)
        return point(*(xs if w == 1 else [quotient(x, w) for x in xs]))  #68 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 f, p', {"f": 'Transformation', "p": 'T.Any', "return": 'T.Any'})  #64 (line in Coconut source)
    def _onPoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #66 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0  #66 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                f = _coconut_match_set_name_f  #66 (line in Coconut source)
                p = _coconut_match_set_name_p  #66 (line in Coconut source)

                *xs, w = toList(mult(f.transformationMatrix, [*p._coords(), 1]))  #67 (line in Coconut source)
                return _coconut_tail_call_of(point)(*(xs if w == 1 else [quotient(x, w) for x in xs]))  #68 (line in Coconut source)



        if _coconut_match_check_0 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _onPoint', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def transformBy(f: Transformation, x: T.Any) -> T.Any:  #71 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #73 (line in Coconut source)
            v = x  #73 (line in Coconut source)
            """
        transformBy :: IsTransformable g => Transformation (Dimension g) (NumType g) -> g -> g
        -- applies a transformation to anything that's made from points, which moves a vector
        -- as it does the difference between two points
        """  #78 (line in Coconut source)
            return vectorFromList(  #79 (line in Coconut source)
                list(toList(T.cast(T.Any, mult(f.transformationMatrix, [*toList(T.cast(T.Any, v)), 0]))))[  #80 (line in Coconut source)
                    :-1])  #81 (line in Coconut source)
        return pmap(_coconut_partial(_onPoint, f), x)  #84 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 f, x', {"f": 'Transformation', "x": 'T.Any', "return": 'T.Any'})  #71 (line in Coconut source)
    def transformBy(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #73 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #73 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_2  #73 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, Vector):  #73 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_3  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                f = _coconut_match_set_name_f  #73 (line in Coconut source)
                v = _coconut_match_set_name_v  #73 (line in Coconut source)

                """
        transformBy :: IsTransformable g => Transformation (Dimension g) (NumType g) -> g -> g
        -- applies a transformation to anything that's made from points, which moves a vector
        -- as it does the difference between two points
        """  #78 (line in Coconut source)
                return _coconut_tail_call_of(vectorFromList)(  #79 (line in Coconut source)
                    list(toList(T.cast(T.Any, mult(f.transformationMatrix, [*toList(T.cast(T.Any, v)), 0]))))[  #80 (line in Coconut source)
                        :-1])  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #84 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_4  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                f = _coconut_match_set_name_f  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)

                return _coconut_tail_call_of(pmap)(_coconut_partial(_onPoint, f), x)  #84 (line in Coconut source)



        if _coconut_match_check_1 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def transformBy', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




def transformAllBy(f: Transformation, xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #87 (line in Coconut source)
    """
    transformAllBy :: (Functor c, IsTransformable g) => Transformation (Dimension g) (NumType g) -> c g -> c g
    """  #90 (line in Coconut source)
    return [transformBy(f, x) for x in xs]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transformAllBy)  #87 (line in Coconut source)


def translation(v: T.Any) -> Transformation:  #94 (line in Coconut source)
    """
    translation :: (Num r, Arity d, Arity (d + 1)) => Vector d r -> Transformation d r
    """  #97 (line in Coconut source)
    _coconut_where_xs_0 = list(toList(v))  #106 (line in Coconut source)
    _coconut_where_size_0 = len(_coconut_where_xs_0)  #107 (line in Coconut source)


    return Transformation(  #98 (line in Coconut source)
        Matrix([  #99 (line in Coconut source)
                *([*(int(i == j) for j in range(_coconut_where_size_0)), x] for i, x in enumerate(_coconut_where_xs_0)), [*([0,] * _coconut_where_size_0), 1]]))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(translation)  #94 (line in Coconut source)


def scaling(v: T.Any) -> Transformation:  #110 (line in Coconut source)
    """
    scaling :: (Num r, Arity d, Arity (d + 1)) => Vector d r -> Transformation d r
    -- with a factor for each direction
    """  #114 (line in Coconut source)
    _coconut_where_xs_1 = [*toList(v), 1]  #118 (line in Coconut source)


    return Transformation(  #115 (line in Coconut source)
        Matrix(([x if i == j else 0 for j in range(len(_coconut_where_xs_1))] for i, x in enumerate(_coconut_where_xs_1))))  #116 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaling)  #110 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def uniformScaling(x: T.Any, dimensions: int=2) -> Transformation:  #121 (line in Coconut source)
    """
    uniformScaling :: (Num r, Arity d, Arity (d + 1)) => r -> Transformation d r
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(scaling)([x,] * dimensions)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformScaling)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def translateBy(v: T.Any, x: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    translateBy :: (IsTransformable g, Num (NumType g)) => Vector (Dimension g) (NumType g) -> g -> g
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(transformBy)(translation(v), x)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(translateBy)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def scaleBy(v: T.Any, x: T.Any) -> T.Any:  #135 (line in Coconut source)
    """
    scaleBy :: (IsTransformable g, Num (NumType g)) => Vector (Dimension g) (NumType g) -> g -> g
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(transformBy)(scaling(v), x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleBy)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def scaleUniformlyBy(factor: T.Any, x: T.Any) -> T.Any:  #142 (line in Coconut source)
    """
    scaleUniformlyBy :: (IsTransformable g, Num (NumType g)) => NumType g -> g -> g
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(pmap)((lambda p: point(*(factor * a for a in coreOf(p)._coords()))), x)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scaleUniformlyBy)  #142 (line in Coconut source)


def rotateTo(axes: _coconut.typing.Iterable[T.Any]) -> Transformation:  #149 (line in Coconut source)
    """
    rotateTo :: Num r => Vector 3 (Vector 3 r) -> Transformation 3 r
    -- turns these unit vectors, which are perpendicular to each other, into the axes
    """  #153 (line in Coconut source)
    return Transformation(  #154 (line in Coconut source)
        Matrix([*([*toList(T.cast(T.Any, v)), 0] for v in axes), [0, 0, 0, 1]]))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotateTo)  #149 (line in Coconut source)


def skewX(factor: T.Any) -> Transformation:  #159 (line in Coconut source)
    """
    skewX :: Num r => r -> Transformation 2 r
    """  #162 (line in Coconut source)
    return Transformation(Matrix([[1, factor, 0], [0, 1, 0], [0, 0, 1]]))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skewX)  #159 (line in Coconut source)


def rotation(angle: T.Any) -> Transformation:  #166 (line in Coconut source)
    """
    rotation :: Floating r => r -> Transformation 2 r
    -- counterclockwise around the origin, by an angle in radians
    """  #170 (line in Coconut source)
    _coconut_where_c_0 = cos(angle)  #172 (line in Coconut source)
    _coconut_where_s_0 = sin(angle)  #173 (line in Coconut source)


    return Transformation(Matrix([[_coconut_where_c_0, -_coconut_where_s_0, 0], [_coconut_where_s_0, _coconut_where_c_0, 0], [0, 0, 1]]))  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotation)  #166 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def reflection(angle: T.Any) -> Transformation:  #176 (line in Coconut source)
    """
    reflection :: Floating r => r -> Transformation 2 r
    -- in the line through the origin that's at an angle to the x axis
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U7c_U2e_U7c))((_coconut_op_U7c_U2e_U7c)(rotation(angle), reflectionV), rotation(-angle))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reflection)  #176 (line in Coconut source)


reflectionV = Transformation(Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 1]]))  #184 (line in Coconut source)
"""
reflectionV :: Num r => Transformation 2 r
-- turns things upside down
"""  #188 (line in Coconut source)

reflectionH = Transformation(Matrix([[-1, 0, 0], [0, 1, 0], [0, 0, 1]]))  #190 (line in Coconut source)
"""
reflectionH :: Num r => Transformation 2 r
"""  #193 (line in Coconut source)


__all__ = [  #196 (line in Coconut source)
    "identity",  #197 (line in Coconut source)
    "inverseOf",  #198 (line in Coconut source)
    "reflection",  #199 (line in Coconut source)
    "reflectionH",  #200 (line in Coconut source)
    "reflectionV",  #201 (line in Coconut source)
    "rotateTo",  #202 (line in Coconut source)
    "rotation",  #203 (line in Coconut source)
    "scaleBy",  #204 (line in Coconut source)
    "scaleUniformlyBy",  #205 (line in Coconut source)
    "scaling",  #206 (line in Coconut source)
    "skewX",  #207 (line in Coconut source)
    "transformAllBy",  #208 (line in Coconut source)
    "Transformation",  #209 (line in Coconut source)
    "transformBy",  #210 (line in Coconut source)
    "translateBy",  #211 (line in Coconut source)
    "translation",  #212 (line in Coconut source)
    "uniformScaling", "_coconut_op_U7c_U2e_U7c"]  #213 (line in Coconut source)
